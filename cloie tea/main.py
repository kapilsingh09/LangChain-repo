from fastapi import FastAPI, HTTPException
import uvicorn
from src.data import collect_and_merge_data

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello from cloies-tea!"}


@app.post("/collect")
async def collect_data(hackernews_limit: int = 7, save_to_file: bool = True):
    """Collect data from GitHub and Hacker News concurrently, save to DB, and return the collected data."""
    try:
        result = await collect_and_merge_data(
            hackernews_limit=hackernews_limit,
            save_to_db=True,
            save_to_file=save_to_file,
        )
        return {
            "total": result["total"],
            "counts": result["counts"],
            "file_path": result["file_path"],
            "storage": result["storage"],
            "errors": result["errors"],
            "data": result["items"],
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
