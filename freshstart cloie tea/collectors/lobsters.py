# ===== File: collectors/lobsters.py =====
"""Lobsters hottest stories."""

import asyncio

from common import RT, extract_article, get, make_client, make_item, strip_html


async def _build_item(client, story: dict) -> dict | None:
    url = story["url"]
    text = await extract_article(client, url) or strip_html(story.get("description", ""), RT["fetch_max_chars"])
    if not text:
        return None

    return make_item(
        source="lobsters",
        source_id=story.get("short_id", url),
        title=story.get("title", ""),
        url=url,
        score=story.get("score", 0),
        metrics={"score": story.get("score", 0), "comments": story.get("comment_count", 0)},
        topics=story.get("tags", []),
        published_at=story.get("created_at", ""),
        content=text,
    )


async def collect(cfg: dict) -> list[dict]:
    async with make_client() as client:
        resp = await get(client, "https://lobste.rs/hottest.json")
        # only stories linking to an external article; extra ones cover extraction failures
        stories = [s for s in resp.json() if s.get("url")][: cfg["limit"] + cfg["extract_buffer"]]
        results = await asyncio.gather(*(_build_item(client, s) for s in stories))
    return [i for i in results if i][: cfg["limit"]]