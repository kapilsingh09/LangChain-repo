# ===== File: collectors/rss_feeds.py =====
"""One generic RSS collector that replaces the Ars Technica, TechCrunch and
The Hacker News copies, plus the AI-lab feeds. Add a feed in config.py only."""

import asyncio

import feedparser

from common import (RT, extract_article, get, log, make_client, make_item,
                    strip_html)


async def _build_item(client, name: str, feed_cfg: dict, entry) -> dict | None:
    """Turn one RSS entry into a standard item (full article if enabled, else summary)."""
    url = entry.get("link", "")
    if not url:
        return None

    summary = strip_html(entry.get("summary", ""), RT["fetch_max_chars"])

    text = None
    if feed_cfg["fetch_full_text"]:
        text = await extract_article(client, url)
    text = text or (summary if len(summary) > 100 else None)  # fall back to RSS summary
    if not text:
        return None

    tags = [t.get("term", "") for t in entry.get("tags", []) if t.get("term")]
    return make_item(
        source=feed_cfg["label"],
        source_id=str(entry.get("id", url)),
        title=entry.get("title", ""),
        url=url,
        topics=tags,
        published_at=entry.get("published", ""),
        description=summary,
        content=text,
    )


async def _collect_one_feed(client, name: str, feed_cfg: dict) -> list[dict]:
    resp = await get(client, feed_cfg["url"])
    feed = await asyncio.to_thread(feedparser.parse, resp.text)

    # take a few extra entries in case some articles fail to extract
    entries = feed.entries[: feed_cfg["limit"] + feed_cfg["buffer"]]
    results = await asyncio.gather(*(_build_item(client, name, feed_cfg, e) for e in entries))
    return [i for i in results if i][: feed_cfg["limit"]]


async def collect(cfg: dict) -> list[dict]:
    feeds = {n: f for n, f in cfg["feeds"].items() if f.get("enabled", True)}
    items: list[dict] = []

    async with make_client() as client:
        results = await asyncio.gather(
            *(_collect_one_feed(client, n, f) for n, f in feeds.items()),
            return_exceptions=True,   # one broken feed must not kill the others
        )

    for name, res in zip(feeds, results):
        if isinstance(res, Exception):
            log.warning(f"[rss:{name}] failed: {res}")
        else:
            log.info(f"[rss:{name}] {len(res)} items")
            items.extend(res)
    return items