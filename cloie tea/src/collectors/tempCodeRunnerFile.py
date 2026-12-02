import asyncio
import feedparser
import httpx
import trafilatura


# =====================================
# CONFIGURATION
# =====================================

HEADERS = {"User-Agent": "TrendDiscoveryAgent/1.0"}
CONTENT_MAX_CHARS = 12000
MAX_CONCURRENT_REQUESTS = 5

RSS_FEEDS = {
    "openai_news": "https://openai.com/news/rss.xml",
    "google_ai": "https://blog.google/innovation-and-ai/technology/ai/rss/",
    "verge_ai": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
}


# =====================================
# 1. HUGGING FACE DAILY PAPERS
# =====================================

async def collect_hf_daily_papers(limit: int = 5) -> list[dict]:
    async with httpx.AsyncClient(timeout=20, headers=HEADERS) as client:
        resp = await client.get("https://huggingface.co/api/daily_papers")
        resp.raise_for_status()
        papers = resp.json()

    papers.sort(key=lambda p: p.get("paper", {}).get("upvotes", 0), reverse=True)
    results = []
    for entry in papers[:limit]:
        p = entry.get("paper", {})
        arxiv_id = p.get("id", "")
        results.append({
            "source": "hf_papers",
            "title": p.get("title", ""),
            "url": f"https://huggingface.co/papers/{arxiv_id}",
            "score": p.get("upvotes", 0),
            "metrics": {"upvotes": p.get("upvotes", 0)},
            "created_at": p.get("publishedAt", ""),
            "description": "",
            "content": (p.get("summary") or "")[:CONTENT_MAX_CHARS],
        })
    return results


# =====================================
# 2. HUGGING FACE TRENDING MODELS
# =====================================

async def collect_hf_trending_models(limit: int = 5) -> list[dict]:
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    async with httpx.AsyncClient(timeout=20, headers=HEADERS) as client:
        resp = await client.get(
            "https://huggingface.co/api/models",
            params={
                "sort": "trendingScore",
                "direction": -1,
                "limit": limit,
            },
        )
        resp.raise_for_status()
        models = resp.json()

        async def _enrich(m: dict) -> dict:
            model_id = m.get("id", "")
            readme_text = ""
            async with semaphore:
                try:
                    r = await client.get(
                        f"https://huggingface.co/{model_id}/raw/main/README.md",
                        follow_redirects=True,
                    )
                    if r.status_code == 200:
                        readme_text = r.text[:CONTENT_MAX_CHARS]
                except Exception:
                    pass

            tags = m.get("tags") or []
            pipeline = m.get("pipeline_tag") or ""
            fallback_desc = f"Task: {pipeline or 'N/A'} | Tags: {', '.join(tags[:10])}"

            return {
                "source": "hf_models",
                "title": model_id,
                "full_name": model_id,
                "url": f"https://huggingface.co/{model_id}",
                "score": m.get("likes", 0),
                "metrics": {
                    "likes": m.get("likes", 0),
                    "downloads": m.get("downloads", 0),
                    "trending_score": m.get("trendingScore", 0),
                },
                "topics": tags[:10],
                "created_at": m.get("createdAt", ""),
                "description": fallback_desc,
                "content": readme_text or fallback_desc,
            }

        return await asyncio.gather(*(_enrich(m) for m in models))


# =====================================
# 3. LOBSTE.RS HOTTEST STORIES
# =====================================

async def collect_lobsters(limit: int = 5) -> list[dict]:
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    async with httpx.AsyncClient(timeout=20, headers=HEADERS) as client:
        resp = await client.get("https://lobste.rs/hottest.json")
        resp.raise_for_status()
        stories = [s for s in resp.json() if s.get("url")][:limit]

        async def _enrich(s: dict) -> dict:
            text = ""
            async with semaphore:
                try:
                    page = await client.get(s["url"], follow_redirects=True)
                    text = await asyncio.to_thread(trafilatura.extract, page.text) or ""
                except Exception:
                    text = s.get("description", "")

            return {
                "source": "lobsters",
                "title": s.get("title", ""),
                "url": s["url"],
                "score": s.get("score", 0),
                "metrics": {
                    "score": s.get("score", 0),
                    "comments": s.get("comment_count", 0),
                },
                "topics": s.get("tags", []),
                "created_at": s.get("created_at", ""),
                "description": ", ".join(s.get("tags", [])),
                "content": (text or s.get("description", ""))[:CONTENT_MAX_CHARS],
            }

        return await asyncio.gather(*(_enrich(s) for s in stories))


# =====================================
# 4. OFFICIAL AI LAB & TECH RSS FEEDS
# =====================================

async def collect_rss_feeds(per_feed: int = 3) -> list[dict]:
    async with httpx.AsyncClient(timeout=20, headers=HEADERS) as client:
        items = []
        for name, feed_url in RSS_FEEDS.items():
            try:
                r = await client.get(feed_url, follow_redirects=True)
                r.raise_for_status()
                feed = feedparser.parse(r.text)
                for entry in feed.entries[:per_feed]:
                    items.append({
                        "source": name,
                        "title": entry.get("title", ""),
                        "url": entry.get("link", ""),
                        "score": 500,
                        "metrics": {},
                        "created_at": entry.get("published", ""),
                        "description": "",
                        "content": (entry.get("summary") or "")[:CONTENT_MAX_CHARS],
                    })
            except Exception as e:
                print(f"[RSS failed - {name}]: {e}")
        return items


# =====================================
# COLLECT ALL + MAIN
# =====================================

async def collect_all() -> list[dict]:
    """Run all collectors concurrently; skip any source that errors out."""
    tasks = {
        "hf_papers": collect_hf_daily_papers(limit=5),
        "hf_models": collect_hf_trending_models(limit=5),
        "lobsters": collect_lobsters(limit=5),
        "rss": collect_rss_feeds(per_feed=3),
    }

    results = await asyncio.gather(*tasks.values(), return_exceptions=True)

    all_items = []
    for name, res in zip(tasks.keys(), results):
        if isinstance(res, Exception):
            print(f"[{name}] failed: {res}")
        else:
            print(f"[{name}] collected {len(res)} items")
            all_items.extend(res)

    return all_items


async def main():
    items = await collect_all()

    print("\n================ RESULTS ================")
    print(f"Total collected items: {len(items)}\n")
    import json
    from pathlib import Path


    folder = Path("output")
    folder.mkdir(parents=True, exist_ok=True)

    file_path = folder / "collected_items_rss.json"

    file_path.write_text(
        json.dumps(items, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    for i, item in enumerate(items, start=1):
        print(f"#{i} [{item['source']}] {item['title']}")
        print(f"   URL   : {item['url']}")
        print(f"   Score : {item['score']} | Metrics: {item.get('metrics', {})}")
        preview = (item.get("content") or "").replace("\n", " ")[:200]
        print(f"   Preview: {preview}...")
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())