import asyncio
from datetime import datetime, timezone

import feedparser
import httpx
import trafilatura

ARS_FEED_URL = "https://feeds.arstechnica.com/arstechnica/index"
ARS_TOP_N = 5
ARS_EXTRACT_BUFFER = 5
ARS_ARTICLE_MAX_CHARS = 15000
ARS_MAX_CONCURRENT = 5

ARS_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; TrendDiscoveryAgent/1.0)"
}


async def _fetch_ars_article(client: httpx.AsyncClient, url: str) -> str | None:
    try:
        resp = await client.get(url, follow_redirects=True, timeout=20)
        resp.raise_for_status()
        text = await asyncio.to_thread(
            trafilatura.extract,
            resp.text,
            include_comments=False,
            include_tables=True,
        )
        return text[:ARS_ARTICLE_MAX_CHARS] if text else None
    except Exception as e:
        print(f"[Ars Technica] Could not extract {url}: {e}")
        return None


async def collect_ars_technica(limit: int = ARS_TOP_N) -> list[dict]:
    async with httpx.AsyncClient(timeout=20, headers=ARS_HEADERS) as client:
        resp = await client.get(ARS_FEED_URL, follow_redirects=True)
        resp.raise_for_status()

        feed = await asyncio.to_thread(feedparser.parse, resp.text)
        candidates = feed.entries[: limit + ARS_EXTRACT_BUFFER]
        print(f"[Ars Technica] Selected {len(candidates)} candidate articles")

        semaphore = asyncio.Semaphore(ARS_MAX_CONCURRENT)

        async def process_entry(entry):
            async with semaphore:
                url = entry.get("link", "")
                if not url:
                    return None

                article_text = await _fetch_ars_article(client, url)
                summary = entry.get("summary", "")

                final_text = article_text or (summary[:ARS_ARTICLE_MAX_CHARS] if len(summary) > 100 else None)
                if not final_text:
                    return None

                tags = [t.get("term", "") for t in entry.get("tags", []) if t.get("term")]
                published = entry.get("published", "")

                return {
                    "source": "Ars Technica",
                    "source_id": str(entry.get("id", url)),
                    "title": entry.get("title", ""),
                    "url": url,
                    "score": 500,
                    "topics": tags,
                    "published_at": published,
                    "created_at": published,
                    "collected_at": datetime.now(timezone.utc).isoformat(),
                    "description": summary,
                    "article_text": final_text,
                }

        results = await asyncio.gather(*(process_entry(e) for e in candidates))
        articles = [item for item in results if item][:limit]
        print(f"[Ars Technica] Final articles: {len(articles)}")
        return articles


async def main():
    ars_data = await collect_ars_technica()
    for i, item in enumerate(ars_data, 1):
        print(f"\n#{i} TITLE: {item['title']}")
        print("URL:", item["url"])
        print("PREVIEW:", item["article_text"][:300].replace("\n", " "))
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())