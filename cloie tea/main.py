from fastapi import FastAPI, HTTPException
import uvicorn

from src.collectors import collect_github_repos, collect_hackernews
from src.db import get_all_collected_data
from src.merger.merge_collectors_res import collect_and_merge_all
from src.workflows.todayfeed import TodayFeedConfigurationError, run_todayfeed

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello from cloies-tea!"}


@app.get("/todayfeed")
async def get_todayfeed():
    """Run the daily trend digest workflow and return its summaries."""
    try:
        return await run_todayfeed()
    except TodayFeedConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/collect")
async def collect_data():
    """Collect data from all collectors, merge into data/merged_data.json, and store in MongoDB."""
    try:
        return await collect_and_merge_all()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/data")
async def get_collected_data(limit: int = 100, source: str | None = None):
    """Fetch merged collector data stored in MongoDB."""
    try:
        items = await get_all_collected_data(limit=limit, source=source)
        return {"total": len(items), "items": items}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/github/repos")
async def get_github_repos(limit: int = 5):
    """Fetch GitHub repositories and store them in MongoDB."""
    repositories = await collect_github_repos(limit=limit, save_to_db=True)
    return {"total": len(repositories), "repositories": repositories}


@app.get("/hackernews/stories")
async def get_hackernews_stories(limit: int = 5):
    """Fetch Hacker News stories and store them in MongoDB."""
    stories = await collect_hackernews(limit=limit, save_to_db=True)
    return {"total": len(stories), "stories": stories}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
