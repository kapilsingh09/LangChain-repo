from fastapi import FastAPI, HTTPException
import httpx
import uvicorn

from src.collectors.github import collect_github_repos
from src.collectors.hackernew import collect_hackernews
from src.db import (
    remove_github_repository,
    remove_hackernews_story,
    upsert_github_repositories,
    upsert_hackernews_stories,
)
from src.data import (
    collect_and_store_all,
    collect_and_store_github,
    collect_and_store_hackernews,
)

app = FastAPI(title="cloie-tea", version="2.0")


# =====================================
# ROOT
# =====================================

@app.get("/")
def root():
    return {"message": "Hello from cloies-tea!"}


# =====================================
# UNIFIED: Collect All → MongoDB
# =====================================

@app.post("/collect/all")
async def collect_all_sources():
    """Collect from ALL sources (GitHub + Hacker News) and store in MongoDB."""
    result = await collect_and_store_all()
    # Remove raw items from response (too large for API)
    result.pop("all_items", None)
    return result


# =====================================
# GITHUB
# =====================================

@app.get("/github/repos")
async def get_github_repos():
    """Fetch GitHub repos (without storing)."""
    repositories = await collect_github_repos()
    return {"repositories": repositories}


@app.post("/github/repos/collect")
async def collect_and_store_github_repos():
    """Collect GitHub repos and store them in MongoDB."""
    result = await collect_and_store_github()
    result.pop("items", None)
    return result


@app.delete("/github/repos/{source_id}")
async def delete_github_repo(source_id: str):
    deleted = await remove_github_repository(source_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Repository not found")
    return {"deleted": True, "source_id": source_id}


# =====================================
# HACKER NEWS
# =====================================

@app.get("/hackernews/stories")
async def get_hackernews_stories(limit: int = 7):
    """Fetch Hacker News stories (without storing)."""
    stories = await collect_hackernews(limit=limit)
    return {"stories": stories}


@app.post("/hackernews/stories/collect")
async def collect_and_store_hn_stories(limit: int = 7):
    """Collect Hacker News stories and store them in MongoDB."""
    result = await collect_and_store_hackernews(limit=limit)
    result.pop("items", None)
    return result


@app.delete("/hackernews/stories")
async def delete_hackernews_story(url: str):
    deleted = await remove_hackernews_story(url)
    if not deleted:
        raise HTTPException(status_code=404, detail="Story not found")
    return {"deleted": True, "url": url}


# =====================================
# HACKERRANK (existing)
# =====================================

HACKERRANK_API = (
    "https://www.hackerrank.com/rest/contests/master/challenges"
)


@app.get("/hackerrank-test")
async def hackerrank_test():
    params = {
        "offset": 0,
        "limit": 7,
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.get(
                HACKERRANK_API,
                params=params,
                headers=headers,
            )

            response.raise_for_status()
            data = response.json()

        challenges = data.get("models", [])

        results = []

        for challenge in challenges:
            results.append({
                "source": "hackerrank",
                "source_id": str(challenge.get("id")),
                "title": challenge.get("name"),
                "slug": challenge.get("slug"),
                "category": challenge.get("category"),
                "difficulty": challenge.get("difficulty_name"),
                "description": challenge.get("preview"),
                "total_count": challenge.get("total_count"),
                "solved_count": challenge.get("solved_count"),
                "success_ratio": challenge.get("success_ratio"),
                "created_at": challenge.get("created_at"),
                "updated_at": challenge.get("updated_at"),
                "tags": challenge.get("tag_names", []),
                "url": (
                    "https://www.hackerrank.com/challenges/"
                    f"{challenge.get('slug')}"
                ),
            })

        return {
            "source": "hackerrank",
            "total_available": data.get("total"),
            "fetched": len(results),
            "challenges": results,
        }

    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code,
            detail="HackerRank API returned an error",
        )

    except httpx.RequestError as e:
        raise HTTPException(
            status_code=502,
            detail=f"Could not connect to HackerRank: {str(e)}",
        )

    except ValueError:
        raise HTTPException(
            status_code=502,
            detail="HackerRank returned invalid JSON",
        )


# =====================================
# LEGACY ITEMS (keeping for backward compat)
# =====================================

_items = []


@app.post("/add/{item}")
def add_item(item: str):
    _items.append(item)
    return {"message": f"Item added: {item}"}


@app.get("/items")
def get_items():
    return {"items": _items}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
