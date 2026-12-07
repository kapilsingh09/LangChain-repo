# ===== File: collectors/hackernews.py =====
"""Hacker News front-page stories with an external article."""

import asyncio

from common import TrendItem, get, log, make_client, make_item, extract_article

BASE_URL = "https://hacker-news.firebaseio.com/v0"


async def _fetch_story(client, story_id: int) -> dict | None:
    resp = await get(client, f"{BASE_URL}/item/{story_id}.json")
    return resp.json()


async def _build_item(client, story: dict) -> TrendItem | None:
    text = await extract_article(client, story["url"])  # handles HTML and PDF
    if not text:
        return None
    return make_item(
        source="hackernews",
        source_id=str(story["id"]),
        title=story.get("title", ""),
        url=story["url"],
        score=story.get("score"),
        metrics={"points": story.get("score"), "comments": story.get("descendants")},
        published_at=story.get("time"),   # unix time, converted by make_item
        description=story.get("text"),
        content=text,
    )


async def collect(cfg: dict) -> list[TrendItem]:
    async with make_client() as client:
        # 1. front-page ids
        resp = await get(client, f"{BASE_URL}/topstories.json")
        ids = resp.json()[: cfg["candidates"]]

        # 2. story details (a failed fetch is skipped instead of crashing the run)
        stories = await asyncio.gather(*(_fetch_story(client, i) for i in ids), return_exceptions=True)
        stories = [s for s in stories if isinstance(s, dict)]

        # 3. keep real stories with an external link above the points threshold
        candidates = [
            s for s in stories
            if s.get("type") == "story" and s.get("url") and s.get("score", 0) >= cfg["min_points"]
        ]
        candidates.sort(key=lambda s: s.get("score", 0), reverse=True)
        candidates = candidates[: cfg["limit"] + cfg["extract_buffer"]]
        log.info(f"[hackernews] {len(candidates)} candidate stories")

        # 4. extract article text
        results = await asyncio.gather(*(_build_item(client, s) for s in candidates))

    return [i for i in results if i][: cfg["limit"]]