import asyncio
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

from src.collectors.github import collect_github_repos
from src.collectors.hackernew import collect_hackernews
from src.config.config import PROJECT_ROOT
from src.db import upsert_github_repositories, upsert_hackernews_stories


DATA_DIR = PROJECT_ROOT / "data"
MERGED_DATA_FILE = DATA_DIR / "merged_data.json"


def _json_default(value: Any) -> str:
    if isinstance(value, datetime):
        return value.isoformat()
    return str(value)


def save_merged_data_to_file(
    items: list[dict[str, Any]],
    counts: dict[str, int],
    output_path: Path = MERGED_DATA_FILE,
) -> Path:
    """Write merged collector data into a single JSON file inside the data folder."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "merged_at": datetime.now(timezone.utc).isoformat(),
        "total": len(items),
        "counts": counts,
        "items": items,
    }
    output_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, default=_json_default),
        encoding="utf-8",
    )
    return output_path


async def collect_and_merge_data(
    hackernews_limit: int = 7,
    save_to_db: bool = True,
    save_to_file: bool = True,
    output_path: Path = MERGED_DATA_FILE,
) -> dict[str, Any]:
    """Collect data from all collectors, merge into data/merged_data.json, and store in MongoDB."""
    github_result, hn_result = await asyncio.gather(
        collect_github_repos(save_to_db=False),
        collect_hackernews(limit=hackernews_limit, save_to_db=False),
        return_exceptions=True,
    )

    errors: dict[str, str] = {}
    if isinstance(github_result, Exception):
        errors["github"] = str(github_result)
        github_repos: list[dict[str, Any]] = []
    else:
        github_repos = list(github_result)

    if isinstance(hn_result, Exception):
        errors["hackernews"] = str(hn_result)
        hackernews_stories: list[dict[str, Any]] = []
    else:
        hackernews_stories = list(hn_result)

    merged_items = [*github_repos, *hackernews_stories]
    counts = {
        "github": len(github_repos),
        "hackernews": len(hackernews_stories),
    }

    file_path: str | None = None
    if save_to_file:
        saved_path = save_merged_data_to_file(merged_items, counts, output_path=output_path)
        file_path = str(saved_path)

    storage: dict[str, dict[str, int]] = {}
    if save_to_db:
        if github_repos:
            storage["github"] = await upsert_github_repositories(github_repos)
        if hackernews_stories:
            storage["hackernews"] = await upsert_hackernews_stories(hackernews_stories)

    return {
        "total": len(merged_items),
        "counts": counts,
        "file_path": file_path,
        "storage": storage,
        "errors": errors,
        "items": merged_items,
    }


if __name__ == "__main__":
    summary = asyncio.run(collect_and_merge_data())
    print(
        f"Merged {summary['total']} items "
        f"(github={summary['counts']['github']}, hackernews={summary['counts']['hackernews']}) "
        f"-> {summary['file_path']}"
    )
    if summary["storage"]:
        print("MongoDB storage:", summary["storage"])
    if summary["errors"]:
        print("Errors:", summary["errors"])
