# ===== File: collector.py =====
"""Calls every collector and saves all the data into ONE txt file."""

import asyncio
from datetime import datetime, timezone
from pathlib import Path

from collectors import github_repos, hackernews, hf, lobsters, rss_feeds
from common import log, setup_logging
from config import CONFIG

# Where the combined data is saved
OUTPUT_FILE = Path(CONFIG["output"]["folder"]) / "collected_data.txt"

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

async def collect_all() -> list[dict]:
    """Run all enabled collectors at the same time; a failed one is skipped."""
    enabled = {
        name: fn for name, fn in COLLECTORS.items()
        if CONFIG["sources"].get(name, {}).get("enabled", False)
    }

    results = await asyncio.gather(
        *(fn(CONFIG["sources"][name]) for name, fn in enabled.items()),
        return_exceptions=True,
    )

    items: list[dict] = []
    for name, res in zip(enabled, results):
        if isinstance(res, Exception):
            log.warning(f"[{name}] FAILED: {res!r}")
        else:
            log.info(f"[{name}] collected {len(res)} items")
            items.extend(res)
    return items


# ---------------------------------------------------------------
# 2. Turn one item into readable text
# ---------------------------------------------------------------

def format_item(number: int, item: dict) -> str:
    topics = ", ".join(item["topics"]) if item["topics"] else "-"
    metrics = ", ".join(f"{k}={v}" for k, v in item["metrics"].items()) or "-"

    return (
        f"{'=' * 70}\n"
        f"#{number} [{item['source']}] {item['title']}\n"
        f"URL       : {item['url']}\n"
        f"Published : {item['published_at'] or '-'}\n"
        f"Score     : {item['score']}\n"
        f"Metrics   : {metrics}\n"
        f"Topics    : {topics}\n"
        f"{'-' * 70}\n"
        f"{item['content']}\n"
    )


# ---------------------------------------------------------------
# 3. Save everything in one txt file
# ---------------------------------------------------------------

def save_to_txt(items: list[dict]) -> Path:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    header = (
        f"COLLECTED DATA - {datetime.now(timezone.utc).isoformat()}\n"
        f"Total items: {len(items)}\n\n"
    )
    body = "\n".join(format_item(n, item) for n, item in enumerate(items, start=1))

    OUTPUT_FILE.write_text(header + body, encoding="utf-8")
    return OUTPUT_FILE


# ---------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------

async def main() -> list[dict]:
    setup_logging()
    items = await collect_all()
    path = save_to_txt(items)
    log.info(f"\nSaved {len(items)} items to {path}")
    return items


if __name__ == "__main__":
    asyncio.run(main())