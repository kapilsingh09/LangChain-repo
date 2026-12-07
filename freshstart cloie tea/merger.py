# ===== File: collector.py =====
"""Calls every collector and saves all the data into txt and json files."""

import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Awaitable, Callable

from collectors import github_repos, hackernews, hf, lobsters, rss_feeds
from common import TrendItem, log, setup_logging
from config import CONFIG

# Where the combined data is saved

OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def _next_available_path(base_path: Path) -> Path:
    """Return base_path if free, otherwise <stem>_1<ext>, <stem>_2<ext>, ..."""
    candidate = base_path
    count = 0
    while candidate.exists():
        count += 1
        candidate = base_path.with_name(f"{base_path.stem}_{count}{base_path.suffix}")
    return candidate


OUTPUT_FILE = _next_available_path(OUTPUT_DIR / "collected_data.txt")
OUTPUT_JSON_FILE = _next_available_path(OUTPUT_DIR / "collected_data.json")

# source name in config.py -> collector function
COLLECTORS = {
    "hf_papers": hf.collect_papers,
    "hf_models": hf.collect_models,
    "lobsters": lobsters.collect,
    "github": github_repos.collect,
    "hackernews": hackernews.collect,
    "rss": rss_feeds.collect,
}


# ---------------------------------------------------------------
# 1. Call every enabled collector
# ---------------------------------------------------------------

async def collect_all(
    progress_callback: Callable[[str, bool], Awaitable[None]] | None = None,
) -> list[TrendItem]:
    """Run all enabled collectors at the same time; a failed one is skipped."""
    enabled = {
        name: fn for name, fn in COLLECTORS.items()
        if CONFIG["sources"].get(name, {}).get("enabled", False)
    }
    labels = {
        "hf_papers": "research papers",
        "hf_models": "Hugging Face models",
        "lobsters": "Lobsters stories",
        "github": "GitHub repositories",
        "hackernews": "Hacker News posts",
        "rss": "RSS feeds",
    }
    total = len(enabled)
    completed = 0
    progress_lock = asyncio.Lock()

    async def collect_one(name: str, collector: Callable) -> list[TrendItem]:
        label = labels.get(name, name)
        if progress_callback:
            await progress_callback(f"Collecting {label}...", False)
        try:
            items = await collector(CONFIG["sources"][name])
        except Exception as error:
            log.warning(f"[{name}] FAILED: {error!r}")
            items = []
            message = f"Collector failed for {label}"
        else:
            log.info(f"[{name}] collected {len(items)} items")
            message = f"Collected {len(items)} items from {label}"

        nonlocal completed
        async with progress_lock:
            completed += 1
            completed_count = completed
        if progress_callback:
            await progress_callback(
                f"{message} ({completed_count}/{total} collectors complete)",
                True,
            )
        return items

    collected = await asyncio.gather(
        *(collect_one(name, collector) for name, collector in enabled.items())
    )
    if progress_callback:
        await progress_callback("Merging collected data...", False)

    items = [item for source_items in collected for item in source_items]
    if progress_callback:
        await progress_callback(f"Merged {len(items)} collected items.", True)
    return items


# ---------------------------------------------------------------
# 2. Turn one item into readable text
# ---------------------------------------------------------------

def format_item(number: int, item: TrendItem) -> str:
    metrics = ", ".join(
        f"{key}={value}" for key, value in (item.metadata.get("metrics") or {}).items()
    ) or "-"
    topics = ", ".join(item.metadata.get("topics") or []) or "-"

    return (
        f"{'=' * 70}\n"
        f"SOURCE: {item.source}\n"
        f"#{number} {item.title}\n"
        f"URL       : {item.url or '-'}\n"
        f"Published : {item.published_at or '-'}\n"
        f"Score     : {item.metadata.get('score') if item.metadata.get('score') is not None else '-'}\n"
        f"Metrics   : {metrics}\n"
        f"Topics    : {topics}\n"
        f"{'-' * 70}\n"
        f"{item.metadata.get('content') or ''}\n"
    )


# ---------------------------------------------------------------
# 3. Save everything in one txt file and one json file
# ---------------------------------------------------------------

def save_to_txt(items: list[TrendItem], output_path: Path = OUTPUT_FILE) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    header = (
        f"COLLECTED DATA - {datetime.now(timezone.utc).isoformat()}\n"
        f"Total items: {len(items)}\n\n"
    )
    body = "\n".join(format_item(n, item) for n, item in enumerate(items, start=1))

    output_path.write_text(header + body, encoding="utf-8")
    return output_path


def _json_default(value: Any) -> str:
    if isinstance(value, datetime):
        return value.isoformat()
    return str(value)


def save_to_json(items: list[TrendItem], output_path: Path = OUTPUT_JSON_FILE) -> Path:
    """Save collected items as structured JSON for downstream LangGraph nodes."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "total": len(items),
        "items": [item.model_dump(mode="json") for item in items],
    }
    output_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, default=_json_default),
        encoding="utf-8",
    )
    return output_path


# ---------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------

async def main(save_txt: bool = True, save_json: bool = True) -> list[TrendItem]:
    setup_logging()
    items = await collect_all()

    if save_txt:
        txt_path = save_to_txt(items)
        log.info(f"Saved {len(items)} items to {txt_path}")

    if save_json:
        json_path = save_to_json(items)
        log.info(f"Saved {len(items)} items to {json_path}")

    return items


if __name__ == "__main__":
    asyncio.run(main())