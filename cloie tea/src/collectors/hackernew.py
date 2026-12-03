import asyncio
from datetime import datetime, timezone

import httpx
import trafilatura
import fitz  # PyMuPDF

from src.db import upsert_hackernews_stories


BASE_URL = "https://hacker-news.firebaseio.com/v0"

# =====================================
# CONFIGURATION
# =====================================

TOP_N = 5                   # final number of posts you want
CANDIDATES = 30             # front-page stories to look at before picking the best
EXTRACT_BUFFER = 5          # extra stories tried in case some articles fail to extract
MIN_POINTS = 100            # ignore low-score stories
ARTICLE_MAX_CHARS = 15000
MAX_CONCURRENT_REQUESTS = 5


# =====================================
# FETCH ARTICLE TEXT
# =====================================

async def fetch_article(client, url):
    """Returns article text, or None if it could not be extracted."""
    try:
        response = await client.get(
            url,
            follow_redirects=True,
            timeout=20
        )
        response.raise_for_status()

        content_type = response.headers.get(
            "content-type", ""
        ).lower()

        # PDF article
        if "application/pdf" in content_type or url.lower().endswith(".pdf"):
            pdf = fitz.open(
                stream=response.content,
                filetype="pdf"
            )

            text = "\n".join(page.get_text() for page in pdf)

            return text[:ARTICLE_MAX_CHARS] if text.strip() else None

        # Normal HTML article (run in a thread so it doesn't block the event loop)
        text = await asyncio.to_thread(
            trafilatura.extract,
            response.text,
            include_comments=False,
            include_tables=True
        )

        return text[:ARTICLE_MAX_CHARS] if text else None

    except Exception as e:
        print(f"Could not extract {url}: {e}")
        return None


# =====================================
# COLLECT TOP HACKER NEWS STORIES
# =====================================

async def collect_hackernews(limit: int = TOP_N, save_to_db: bool = True):
    async with httpx.AsyncClient(
        timeout=20,
        headers={"User-Agent": "TrendDiscoveryAgent/1.0"}
    ) as client:

        # ---------- 1. Get front-page story IDs ----------
        response = await client.get(f"{BASE_URL}/topstories.json")
        response.raise_for_status()

        story_ids = response.json()[:CANDIDATES]

        # ---------- 2. Fetch story details ----------
        async def fetch_story(story_id):
            response = await client.get(
                f"{BASE_URL}/item/{story_id}.json"
            )
            response.raise_for_status()
            return response.json()

        stories = await asyncio.gather(
            *(fetch_story(story_id) for story_id in story_ids)
        )

        # ---------- 3. Keep only the important ones ----------
        # real stories, with an external article link, above the points threshold
        candidates = [
            story for story in stories
            if story
            and story.get("type") == "story"
            and story.get("url")
            and story.get("score", 0) >= MIN_POINTS
        ]

        # highest points first
        candidates.sort(
            key=lambda story: story.get("score", 0),
            reverse=True
        )

        # take a few extra in case some articles can't be extracted
        candidates = candidates[: limit + EXTRACT_BUFFER]

        print(f"Selected {len(candidates)} candidate stories")

        # ---------- 4. Extract article text ----------
        semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

        async def process_story(story):
            async with semaphore:
                url = story["url"]
                article_text = await fetch_article(client, url)

                if not article_text:
                    return None

                return {
                    "source": "Hacker News",
                    "source_id": str(story.get("id")),
                    "title": story.get("title"),
                    "url": url,
                    "points": story.get("score", 0),
                    "comments": story.get("descendants", 0),
                    "published_at": story.get("time"),
                    "collected_at": datetime.now(timezone.utc),
                    "article_text": article_text,
                }

        results = await asyncio.gather(
            *(process_story(story) for story in candidates)
        )

        # ---------- 5. Keep top N with valid article text ----------
        stories_list = [item for item in results if item][:limit]

        print(f"Final stories: {len(stories_list)}")

        if save_to_db and stories_list:
            await upsert_hackernews_stories(stories_list)

        return stories_list


# =====================================
# MAIN
# =====================================

if __name__ == "__main__":
    data = asyncio.run(collect_hackernews())

    for i, item in enumerate(data, start=1):
        print(f"\n#{i} TITLE:", item["title"])
        print("URL:", item["url"])
        print("POINTS:", item["points"])
        print("COMMENTS:", item["comments"])
        print("ARTICLE TEXT:")
        print(item["article_text"][:1000])
        print("-" * 60)