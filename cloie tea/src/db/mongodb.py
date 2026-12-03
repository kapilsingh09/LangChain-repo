from collections.abc import Mapping, Sequence
from datetime import datetime, timezone
from typing import Any

from pymongo import ASCENDING, AsyncMongoClient, UpdateOne

from src.config.config import MONGODB_DATABASE, MONGODB_URI


_client: AsyncMongoClient | None = None


def _get_database() -> Any:
    global _client
    if _client is None:
        _client = AsyncMongoClient(
            MONGODB_URI,
            serverSelectionTimeoutMS=5000,
        )
    return _client[MONGODB_DATABASE]


def _normalize_item(item: Mapping[str, Any]) -> dict[str, Any]:
    """Ensure every collected item has source, source_id, and collected_at without mutating input."""
    payload = {k: v for k, v in item.items() if k != "_id"}
    source = str(payload.get("source") or "unknown").strip()
    source_id = payload.get("source_id") or payload.get("url") or payload.get("title") or payload.get("name")
    if not source_id:
        raise ValueError(f"Collected item from '{source}' is missing an identifier (source_id, url, title, or name).")

    payload["source"] = source
    payload["source_id"] = str(source_id)
    payload.setdefault("collected_at", datetime.now(timezone.utc))
    return payload


async def _upsert_by_keys(
    collection: Any,
    items: Sequence[Mapping[str, Any]],
    key_fields: tuple[str, ...],
) -> dict[str, int]:
    """Upsert items into a MongoDB collection using the given unique key fields."""
    if not items:
        return {"inserted": 0, "updated": 0, "matched": 0}

    operations = []
    for item in items:
        payload = _normalize_item(item)
        filter_doc = {field: payload[field] for field in key_fields}
        operations.append(
            UpdateOne(
                filter_doc,
                {"$set": payload},
                upsert=True,
            )
        )

    index_spec = [(field, ASCENDING) for field in key_fields]
    await collection.create_index(index_spec, unique=True)
    result = await collection.bulk_write(operations, ordered=False)

    return {
        "inserted": result.upserted_count,
        "updated": result.modified_count,
        "matched": result.matched_count,
    }


async def upsert_collected_data(
    items: Sequence[Mapping[str, Any]],
) -> dict[str, int]:
    """Upsert merged collector items into the unified collected_data collection."""
    return await _upsert_by_keys(
        _get_database()["collected_data"],
        items,
        ("source", "source_id"),
    )


async def upsert_github_repositories(
    repositories: Sequence[Mapping[str, Any]],
) -> dict[str, int]:
    """Upsert GitHub repositories into github_repositories and collected_data."""
    repo_result = await _upsert_by_keys(
        _get_database()["github_repositories"],
        repositories,
        ("source_id",),
    )
    await upsert_collected_data(repositories)
    return repo_result


async def upsert_hackernews_stories(
    stories: Sequence[Mapping[str, Any]],
) -> dict[str, int]:
    """Upsert Hacker News stories into hackernews_stories and collected_data."""
    hn_result = await _upsert_by_keys(
        _get_database()["hackernews_stories"],
        stories,
        ("source_id",),
    )
    await upsert_collected_data(stories)
    return hn_result


async def remove_github_repository(source_id: str) -> bool:
    db = _get_database()
    result = await db["github_repositories"].delete_one({"source_id": source_id})
    await db["collected_data"].delete_one({"source": "github", "source_id": source_id})
    return result.deleted_count == 1


async def remove_hackernews_story(source_id: str) -> bool:
    db = _get_database()
    result = await db["hackernews_stories"].delete_one({"source_id": source_id})
    await db["collected_data"].delete_one({"source": "Hacker News", "source_id": source_id})
    return result.deleted_count == 1


async def get_all_collected_data(
    limit: int = 100,
    source: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch stored merged data from the collected_data collection."""
    query = {"source": source} if source else {}
    cursor = (
        _get_database()["collected_data"]
        .find(query, {"_id": 0})
        .sort("collected_at", -1)
        .limit(limit)
    )
    return await cursor.to_list(length=limit)
