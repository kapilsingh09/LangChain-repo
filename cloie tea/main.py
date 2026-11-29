import string
from fastapi import FastAPI, HTTPException
import httpx
import uvicorn
from src.collectors.github import collect_github_repos
from src.db import remove_github_repository, upsert_github_repositories

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from cloies-tea!"}

iteam = []
@app.post("/add/{item}")
def add_item(item: str):
    iteam.append(item)
    print(iteam)
    return {"message": f"Item added: {item}"}

@app.get("/items")
def get_items():
    return {"items": iteam}


@app.get("/github/repos")
async def get_github_repos():
    repositories = await collect_github_repos()
    return {"repositories": repositories}


@app.post("/github/repos/collect")
async def collect_and_store_github_repos():
    repositories = await collect_github_repos()
    storage_result = await upsert_github_repositories(repositories)
    return {
        "collected": len(repositories),
        **storage_result,
    }


@app.delete("/github/repos/{source_id}")
async def delete_github_repo(source_id: str):
    deleted = await remove_github_repository(source_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Repository not found")
    return {"deleted": True, "source_id": source_id}




HACKERRANK_API = (
    "https://www.hackerrank.com/rest/contests/master/challenges"
)


@app.get("/")
def home():
    return {"message": "HackerRank API test server is running"}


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


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)