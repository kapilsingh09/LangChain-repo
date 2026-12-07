"""Notebook-compatible cleanup and filtering for collected trend items."""

import html
import re
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any


def final_preprocess(
    raw_items: list[dict[str, Any]],
    max_body_chars: int = 4000,
    min_words: int = 25,
) -> list[dict[str, Any]]:
    """Normalize, deduplicate, clean, filter, and rank collected items."""
    if not raw_items:
        return []

    def to_int(value: Any, default: int = 0) -> int:
        try:
            return int(str(value).strip().replace(",", ""))
        except (ValueError, TypeError):
            return default

    def normalize_date(value: Any) -> str:
        if not value:
            return ""
        date_text = str(value).strip()
        if date_text.isdigit():
            try:
                return datetime.fromtimestamp(
                    int(date_text), tz=timezone.utc
                ).isoformat()
            except (ValueError, OSError):
                return ""
        try:
            parsed = parsedate_to_datetime(date_text)
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return parsed.astimezone(timezone.utc).isoformat()
        except (TypeError, ValueError):
            try:
                parsed = datetime.fromisoformat(date_text.replace("Z", "+00:00"))
            except ValueError:
                return date_text
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return parsed.astimezone(timezone.utc).isoformat()

    def clean_raw_text(text: str, limit_chars: int) -> str:
        if not text:
            return ""

        text = text.replace("\r\n", "\n").replace("\r", "\n")
        text = text.replace("\u00a0", " ").replace("\u200b", "")
        text = html.unescape(text)

        frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", text, flags=re.S)
        if frontmatter and re.search(
            r"(?m)^(license|tags|pipeline_tag|library_name|base_model):",
            frontmatter.group(1),
        ):
            text = text[frontmatter.end() :]

        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"```.*$", "", text, flags=re.S)
        text = re.sub(
            r"<(table|style|script|svg|video|picture)\b[^>]*>.*?</\1>",
            " ",
            text,
            flags=re.S | re.I,
        )
        text = re.sub(r"<table\b[^>]*>.*$", " ", text, flags=re.S | re.I)
        text = re.sub(r"\[!\[.*?\]\(.*?\)\]\([^)]*\)", "", text, flags=re.S)
        text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"<[/a-zA-Z][^>]*$", "", text)
        text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r"\1 (\2)", text)
        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
        text = re.sub(r"(?m)^\|.*\|\s*$", "", text)
        text = re.sub(r"(?m)^\s*[-_*=]{3,}\s*$", "", text)
        text = re.sub(r"(?m)^\s*#{1,6}\s*", "", text)
        text = re.sub(
            r"(?s)\A-?\s*v?\d[\w.-]*\s+Some checks failed.*?"
            r"commits to main since this release\s*",
            "",
            text,
        )
        if re.search(
            r"(?i)(you don't have permission to access|errors\.edgesuite\.net)",
            text,
        ):
            return ""

        cleaned_lines = []
        for line in text.splitlines():
            line = re.sub(r"[ \t]+", " ", line).strip()
            if not line:
                continue
            if re.search(r"([/#\\|_@*I=~])\1{4,}", line):
                continue
            non_space = re.sub(r"\s+", "", line)
            alnum = re.findall(r"\w", non_space)
            if len(non_space) >= 8 and len(alnum) / len(non_space) < 0.45:
                continue
            cleaned_lines.append(line)

        cleaned = "\n".join(cleaned_lines).strip()
        if len(cleaned) > limit_chars:
            cut = cleaned[:limit_chars].rsplit(" ", 1)[0]
            cleaned = (cut or cleaned[:limit_chars]).strip() + " ..."
        return cleaned

    seen_urls: set[str] = set()
    cleaned_items: list[dict[str, Any]] = []

    for raw_item in raw_items:
        item = {**(raw_item.get("metadata") or {}), **raw_item}
        url = str(item.get("url") or "").strip().rstrip("/")
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)

        title = re.sub(
            r"\s+", " ", str(item.get("title") or item.get("name") or "")
        ).strip()
        source = str(item.get("source") or "unknown").strip()
        if re.search(r"\b(webinar|register for the)\b", title, flags=re.I):
            continue

        description = clean_raw_text(str(item.get("description") or ""), 400)
        if description.lower() in {"null", "none", "no description"}:
            description = ""

        raw_body = item.get("article_text") or item.get("readme") or item.get("content") or ""
        body = clean_raw_text(str(raw_body), max_body_chars)
        if description and not body:
            body = description
        elif description and body and (description == body or body.startswith(description[:100])):
            description = ""
        if not body or len(body.split()) < min_words:
            continue

        stars = to_int(item.get("stars"))
        points = to_int(item.get("points"))
        score = to_int(item.get("score")) or stars or points
        topics_value = item.get("topics")
        if isinstance(topics_value, list):
            topics = [str(topic).strip() for topic in topics_value if str(topic).strip()]
        elif (
            isinstance(topics_value, str)
            and topics_value.strip()
            and topics_value.strip().lower() != "none"
        ):
            topics = [topic.strip() for topic in topics_value.split(",") if topic.strip()]
        else:
            topics = []

        cleaned_items.append(
            {
                "source": source,
                "title": title,
                "url": url,
                "score": score,
                "topics": topics,
                "published_at": normalize_date(
                    item.get("published_at") or item.get("created_at")
                ),
                "description": description,
                "content": body,
            }
        )

    cleaned_items.sort(key=lambda item: item["score"], reverse=True)
    return cleaned_items
