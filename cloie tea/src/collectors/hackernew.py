
import asyncio
from datetime import datetime, timezone
import httpx
import trafilatura
import fitz  # PyMuPDF

from src.db import upsert_hackernews_stories

BASE_URL = "https://hacker-news.firebaseio.com/v0"


async def fetch_article(client, url):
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

            text = "\n".join(
                page.get_text() for page in pdf
            )

            return text[:15000]

        # Normal HTML article
        html = response.text

        text = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=True
        )

        return text[:15000] if text else "Article text not found"

    except Exception as e:
        return f"Could not extract article: {e}"


async def collect_hackernews(limit=7, save_to_db: bool = True):
    async with httpx.AsyncClient(
        timeout=20,
        headers={"User-Agent": "TrendDiscoveryAgent/1.0"}
    ) as client:

        # Get story IDs
        response = await client.get(
            f"{BASE_URL}/topstories.json"
        )
        response.raise_for_status()

        story_ids = response.json()[:limit]

        # Fetch story details
        async def fetch_story(story_id):
            response = await client.get(
                f"{BASE_URL}/item/{story_id}.json"
            )
            response.raise_for_status()
            return response.json()

        stories = await asyncio.gather(
            *(fetch_story(story_id) for story_id in story_ids)
        )

        # Extract article text
        async def process_story(story):
            if not story or story.get("type") != "story":
                return None

            url = story.get("url")

            article_text = (
                await fetch_article(client, url)
                if url
                else "No external article URL"
            )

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
            *(process_story(story) for story in stories)
        )

        stories_list = [item for item in results if item]

        if save_to_db and stories_list:
            await upsert_hackernews_stories(stories_list)

        return stories_list


if __name__ == "__main__":
    data = asyncio.run(collect_hackernews(limit=7))

    for item in data:
        print("\nTITLE:", item["title"])
        print("URL:", item["url"])
        print("POINTS:", item["points"])
        print("COMMENTS:", item["comments"])
        print("ARTICLE TEXT:")
        print(item["article_text"][:1000])
        print("-" * 60)
