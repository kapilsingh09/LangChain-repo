# ===== File: common.py =====
"""Shared helpers: HTTP with retries, article extraction, text cleaning, item schema."""

import asyncio
import html
import logging
import re
import threading
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

import httpx
import trafilatura
from pydantic import BaseModel, Field

from config import CONFIG

RT = CONFIG["runtime"]
RETRY_STATUS = {429, 500, 502, 503, 504}

log = logging.getLogger("trend_agent")


def setup_logging() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")


# ---------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------

# One semaphore per event loop, so asyncio.run() can be called more than once.
_semaphores: dict = {}


def _semaphore() -> asyncio.Semaphore:
    loop = asyncio.get_running_loop()
    if loop not in _semaphores:
        _semaphores[loop] = asyncio.Semaphore(RT["max_concurrent_requests"])
    return _semaphores[loop]


def make_client(extra_headers: dict | None = None) -> httpx.AsyncClient:
    """Shared client settings for every collector."""
    headers = {"User-Agent": RT["user_agent"], **(extra_headers or {})}
    return httpx.AsyncClient(
        timeout=RT["timeout_seconds"], headers=headers, follow_redirects=True
    )


async def get(client: httpx.AsyncClient, url: str, **kwargs) -> httpx.Response:
    """GET with a global concurrency limit and retries on temporary errors."""
    for attempt in range(RT["retries"] + 1):
        try:
            async with _semaphore():
                # total time limit; starts only after a semaphore slot is free
                resp = await asyncio.wait_for(
                    client.get(url, **kwargs), RT["timeout_seconds"] * 2
                )
            resp.raise_for_status()
            return resp
        except httpx.HTTPStatusError as e:
            if e.response.status_code not in RETRY_STATUS or attempt == RT["retries"]:
                raise
        except httpx.TransportError:
            if attempt == RT["retries"]:
                raise
        await asyncio.sleep(2 ** attempt)  # backoff: 1s, 2s, ...


# ---------------------------------------------------------------
# Text cleaning (every character removed here is a token saved later)
# ---------------------------------------------------------------

def clean_text(text: str, max_chars: int) -> str:
    """Unescape HTML entities, collapse whitespace, truncate."""
    text = html.unescape(text or "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()[:max_chars]


def strip_html(text: str, max_chars: int = 1000) -> str:
    """For RSS summaries that contain HTML tags."""
    return clean_text(re.sub(r"<[^>]+>", " ", text or ""), max_chars)


def clean_markdown(text: str, max_chars: int) -> str:
    """Strip README noise: front matter, comments, badges, images, html tags."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text or "", flags=re.S)  # YAML front matter
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)               # html comments
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)                 # images / badges
    text = re.sub(r"\[\s*\]\([^)]*\)", "", text)                     # empty links left behind
    text = re.sub(r"<[^>]+>", " ", text)                             # leftover html tags
    return clean_text(text, max_chars)


# PyMuPDF does not support multithreading, so parse one PDF at a time.
_pdf_lock = threading.Lock()


def _pdf_to_text(data: bytes, max_pages: int = 8) -> str:
    import fitz  # PyMuPDF, imported only when a PDF actually shows up

    with _pdf_lock, fitz.open(stream=data, filetype="pdf") as pdf:
        return "\n".join(pdf[i].get_text() for i in range(min(max_pages, pdf.page_count)))


async def extract_article(client: httpx.AsyncClient, url: str, max_chars: int | None = None) -> str | None:
    """Download a page (HTML or PDF) and return clean main text, or None on failure."""
    max_chars = max_chars or RT["fetch_max_chars"]
    try:
        resp = await get(client, url)
        is_pdf = "pdf" in resp.headers.get("content-type", "").lower() or url.lower().endswith(".pdf")
        if is_pdf:
            text = await asyncio.to_thread(_pdf_to_text, resp.content)
        else:
            text = await asyncio.to_thread(
                trafilatura.extract, resp.text,
                include_comments=False,
                include_tables=False,   # tables burn tokens, rarely help trend detection
                favor_precision=True,   # drop boilerplate (menus, footers)
            )
        result = clean_text(text, max_chars) or None
        log.info(f"  {'extracted' if result else 'empty'}: {url}")
        return result
    except Exception as e:
        log.warning(f"  could not extract {url}: {e!r}")
        return None


# ---------------------------------------------------------------
# One standard item shape for every source
# ---------------------------------------------------------------

class TrendItem(BaseModel):
    title: str
    url: str | None = None
    source: str
    description: str | None = None
    published_at: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


def to_iso(value) -> str | None:
    """Normalise unix timestamps, RFC-822 and ISO dates to one UTC ISO string."""
    if not value:
        return None
    try:
        if isinstance(value, (int, float)):
            dt = datetime.fromtimestamp(value, tz=timezone.utc)
        else:
            s = str(value).strip()
            try:
                dt = parsedate_to_datetime(s)                     # "Tue, 03 Dec 2026 10:00:00 GMT"
            except (TypeError, ValueError):
                dt = datetime.fromisoformat(s.replace("Z", "+00:00"))  # "2026-12-03T10:00:00Z"
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).isoformat()
    except Exception:
        return None


def make_item(*, source: str, title: str, url: str | None, content: str | None,
              source_id: str = "", score: float | None = None, metrics: dict | None = None,
              topics: list | None = None, published_at="", description: str | None = None) -> TrendItem:
    """Every collector returns items in exactly this shape."""
    return TrendItem(
        source=source,
        title=(title or "").strip(),
        url=url,
        description=strip_html(description, 300) or None,
        published_at=to_iso(published_at),
        metadata={
            **(metrics or {}),
            "source_id": source_id or None,
            "score": score,
            "metrics": metrics or {},
            "topics": topics or [],
            "collected_at": datetime.now(timezone.utc).isoformat(),
            "content": content or None,
        },
    )