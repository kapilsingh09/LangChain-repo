from collections.abc import Mapping, Sequence
from typing import Any

from pymongo import AsyncMongoClient, UpdateOne

from src.config.config import MONGODB_DATABASE, MONGODB_URI


_client = AsyncMongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000,
)

_db = _client[MONGODB_DATABASE]

# Collections
_repositories = _db["github_repositories"]
_hackernews = _db["hackernews_stories"]


# =====================================
# GITHUB
# =====================================

async def upsert_github_repositories(
    repositories: Sequence[Mapping[str, Any]],
) -> dict[str, int]:
    if not repositories:
        return {"inserted": 0, "updated": 0, "matched": 0}

    operations = []
    for repository in repositories:
        source_id = repository.get("source_id")
        if not isinstance(source_id, str) or not source_id:
            raise ValueError("Each GitHub repository must have a source_id.")

        operations.append(
            UpdateOne(
                {"source_id": source_id},
                {"$set": dict(repository)},
                upsert=True,
            )
        )

    await _repositories.create_index("source_id", unique=True)
    result = await _repositories.bulk_write(operations, ordered=False)

    return {
        "inserted": result.upserted_count,
        "updated": result.modified_count,
        "matched": result.matched_count,
    }


async def remove_github_repository(source_id: str) -> bool:
    result = await _repositories.delete_one({"source_id": source_id})
    return result.deleted_count == 1


# =====================================
# HACKER NEWS
# =====================================

async def upsert_hackernews_stories(
    stories: Sequence[Mapping[str, Any]],
) -> dict[str, int]:
    if not stories:
        return {"inserted": 0, "updated": 0, "matched": 0}

    operations = []
    for story in stories:
        # Use url as unique key; fall back to title if no URL
        unique_key = story.get("url") or story.get("title")
        if not unique_key:
            continue

        operations.append(
            UpdateOne(
                {"url": unique_key},
                {"$set": dict(story)},
                upsert=True,
            )
        )

    if not operations:
        return {"inserted": 0, "updated": 0, "matched": 0}

    await _hackernews.create_index("url", unique=True)
    result = await _hackernews.bulk_write(operations, ordered=False)

    return {
        "inserted": result.upserted_count,
        "updated": result.modified_count,
        "matched": result.matched_count,
    }


async def remove_hackernews_story(url: str) -> bool:
    result = await _hackernews.delete_one({"url": url})
    return result.deleted_count == 1
