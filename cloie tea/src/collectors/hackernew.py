
import asyncio
import httpx
import trafilatura
import fitz  # PyMuPDF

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


async def collect_hackernews(limit=7):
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
                "title": story.get("title"),
                "url": url,
                "points": story.get("score", 0),
                "comments": story.get("descendants", 0),
                "published_at": story.get("time"),
                "article_text": article_text
            }

        results = await asyncio.gather(
            *(process_story(story) for story in stories)
        )
            
        return [item for item in results if item]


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
