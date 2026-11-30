"""
Unified data layer for cloie-tea.

This module merges data from all collectors (GitHub, Hacker News)
and stores everything in MongoDB automatically on collection.
"""

import asyncio
from datetime import datetime, timezone
from typing import Any

from src.collectors.github import collect_github_repos
from src.collectors.hackernew import collect_hackernews
from src.db import upsert_github_repositories, upsert_hackernews_stories


async def collect_and_store_github() -> dict[str, Any]:
    """Collect GitHub repositories and store them in MongoDB."""
    print("\n[data] Collecting GitHub repositories...")
    repos = await collect_github_repos()
    print(f"[data] Collected {len(repos)} GitHub repositories")

    storage = await upsert_github_repositories(repos)
    print(f"[data] GitHub storage: {storage}")

    return {
        "source": "github",
        "collected": len(repos),
        "storage": storage,
        "items": repos,
    }


async def collect_and_store_hackernews(limit: int = 7) -> dict[str, Any]:
    """Collect Hacker News stories and store them in MongoDB."""
    print("\n[data] Collecting Hacker News stories...")
    stories = await collect_hackernews(limit=limit)
    print(f"[data] Collected {len(stories)} Hacker News stories")

    storage = await upsert_hackernews_stories(stories)
    print(f"[data] Hacker News storage: {storage}")

    return {
        "source": "hackernews",
        "collected": len(stories),
        "storage": storage,
        "items": stories,
    }


async def collect_and_store_all(hackernews_limit: int = 7) -> dict[str, Any]:
    """
    Run all collectors concurrently, merge the data, and store
    everything in MongoDB.

    Returns a merged summary with per-source results.
    """
    print("\n========== COLLECT ALL ==========")
    print(f"Started at {datetime.now(timezone.utc).isoformat()}")

    github_result, hackernews_result = await asyncio.gather(
        collect_and_store_github(),
        collect_and_store_hackernews(limit=hackernews_limit),
    )

    merged = {
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "total_items": (
            github_result["collected"] + hackernews_result["collected"]
        ),
        "sources": {
            "github": {
                "collected": github_result["collected"],
                "storage": github_result["storage"],
            },
            "hackernews": {
                "collected": hackernews_result["collected"],
                "storage": hackernews_result["storage"],
            },
        },
        "all_items": github_result["items"] + hackernews_result["items"],
    }

    print(f"\n[data] Total items collected: {merged['total_items']}")
    print("========== DONE ==========\n")

    return merged
