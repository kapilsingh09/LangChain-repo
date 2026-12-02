import asyncio
from fastapi import FastAPI, HTTPException
import uvicorn

from src.collectors import collect_github_repos, collect_hackernews

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello from cloies-tea!"}


@app.post("/collect")
async def collect_data(hackernews_limit: int = 5):
    """Collect data from GitHub and Hacker News concurrently and return the collected data."""
    try:
        github_repos, hackernews_stories = await asyncio.gather(
            collect_github_repos(),
            collect_hackernews(limit=hackernews_limit),
        )
        return {
            "total": len(github_repos) + len(hackernews_stories),
            "counts": {
                "github": len(github_repos),
                "hackernews": len(hackernews_stories),
            },
            "github": github_repos,
            "hackernews": hackernews_stories,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
