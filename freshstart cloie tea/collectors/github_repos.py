# ===== File: collectors/github_repos.py =====
"""Newly created GitHub repositories that are gaining stars fast."""

import asyncio
from datetime import datetime, timedelta, timezone

import httpx

from common import RT, TrendItem, clean_markdown, get, make_client, make_item
from config import GITHUB_TOKEN

BASE_URL = "https://api.github.com"

GITHUB_HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
if GITHUB_TOKEN:
    GITHUB_HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"


async def _fetch_readme(client, full_name: str) -> str | None:
    """Ask GitHub for the raw README directly (no base64 decoding needed)."""
    try:
        resp = await get(
            client, f"{BASE_URL}/repos/{full_name}/readme",
            headers={"Accept": "application/vnd.github.raw+json"},
        )
    except httpx.HTTPError:
        return None   # 404 = repo has no README
    return clean_markdown(resp.text, RT["fetch_max_chars"]) or None


async def _build_item(client, repo: dict) -> TrendItem | None:
    readme = await _fetch_readme(client, repo["full_name"])
    if not readme:
        return None
    return make_item(
        source="github",
        source_id=str(repo["id"]),
        title=repo.get("name", ""),
        url=repo["html_url"],
        score=repo["stargazers_count"],
        metrics={
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "language": repo["language"],
        },
        topics=repo.get("topics") or [],
        published_at=repo["created_at"],
        description=repo.get("description") or "",
        content=readme,
    )


async def collect(cfg: dict) -> list[TrendItem]:
    since = (datetime.now(timezone.utc) - timedelta(days=cfg["days_back"])).strftime("%Y-%m-%d")

    async with make_client(GITHUB_HEADERS) as client:
        # 1. one search call: newest repos above the star threshold
        resp = await get(
            client, f"{BASE_URL}/search/repositories",
            params={
                "q": f"created:>={since} stars:>={cfg['min_stars']}",
                "sort": "stars", "order": "desc",
                "per_page": cfg["limit"] + cfg["extract_buffer"],
            },
        )
        repos = resp.json().get("items", [])

        # 2. READMEs fetched concurrently (global concurrency limit applies)
        results = await asyncio.gather(*(_build_item(client, r) for r in repos))

    return [i for i in results if i][: cfg["limit"]]