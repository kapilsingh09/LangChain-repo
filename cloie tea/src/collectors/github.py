import asyncio
import base64
from datetime import datetime, timedelta, timezone

import httpx

from src.config.config import GITHUB_TOKEN
from src.db import upsert_github_repositories


# =====================================
# CONFIGURATION
# =====================================

BASE_URL = "https://api.github.com"

TOP_N = 5                   # final number of repos you want
FETCH_BUFFER = 5            # extra repos fetched in case some have no README
MIN_STARS = 100
DAYS_BACK = 7
README_MAX_CHARS = 12000
MAX_CONCURRENT_REQUESTS = 5

HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"


# =====================================
# FETCH README
# =====================================

async def fetch_readme(client, full_name):

    url = f"{BASE_URL}/repos/{full_name}/readme"

    response = await client.get(url)

    if response.status_code == 404:
        return None

    response.raise_for_status()

    data = response.json()

    if data.get("encoding") != "base64":
        return None

    content = base64.b64decode(
        data["content"]
    ).decode("utf-8", errors="replace")

    return content[:README_MAX_CHARS]


# =====================================
# COLLECT TOP GITHUB REPOSITORIES
# =====================================

async def collect_github_repos(limit: int = TOP_N, save_to_db: bool = True):

    date = (
        datetime.now(timezone.utc)
        - timedelta(days=DAYS_BACK)
    ).strftime("%Y-%m-%d")

    # ---------- 1. Single search: top repos by stars, any topic ----------
    async with httpx.AsyncClient(
        headers=HEADERS,
        timeout=30
    ) as client:

        params = {
            "q": f"created:>={date} stars:>={MIN_STARS}",
            "sort": "stars",
            "order": "desc",
            "per_page": limit + FETCH_BUFFER,
        }

        response = await client.get(
            f"{BASE_URL}/search/repositories",
            params=params
        )

        response.raise_for_status()

        items = response.json().get("items", [])

    repos = [
        {
            "source": "github",
            "source_id": str(repo["id"]),
            "name": repo["full_name"],
            "title": repo["name"],
            "description": repo["description"],
            "url": repo["html_url"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "language": repo["language"],
            "topics": repo["topics"],
            "created_at": repo["created_at"],
            "updated_at": repo["updated_at"],
            "pushed_at": repo["pushed_at"],
            "collected_at": datetime.now(timezone.utc),
        }
        for repo in items
    ]

    print(f"Found {len(repos)} candidate repositories")

    # ---------- 2. Fetch READMEs concurrently ----------
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    async with httpx.AsyncClient(
        headers=HEADERS,
        timeout=30
    ) as client:

        async def process_repo(repo):

            async with semaphore:

                try:
                    readme = await fetch_readme(
                        client,
                        repo["name"]
                    )

                    repo["readme"] = readme

                    print(
                        f"README fetched: {repo['name']}"
                        if readme
                        else f"README missing: {repo['name']}"
                    )

                except httpx.HTTPError as error:
                    repo["readme"] = None
                    repo["readme_error"] = str(error)

                return repo

        repos = await asyncio.gather(
            *(process_repo(repo) for repo in repos)
        )

    # ---------- 3. Keep only repos with README, then top N ----------
    filtered_repos = [
        repo for repo in repos if repo.get("readme")
    ][:limit]

    print(f"\nSelected top {len(filtered_repos)} repositories")

    if save_to_db and filtered_repos:
        await upsert_github_repositories(filtered_repos)

    return filtered_repos


# =====================================
# MAIN
# =====================================

async def main():

    repos = await collect_github_repos()

    print("\n========== RESULTS ==========")
    print(f"Total repositories: {len(repos)}")

    for i, repo in enumerate(repos, start=1):

        print(f"\n#{i} Repository:", repo["name"])
        print("Stars:", repo["stars"])
        print("Language:", repo["language"])
        print("Description:", repo["description"])
        print("URL:", repo["url"])

        if repo.get("readme"):
            print("README preview:")
            print(repo["readme"][:300])


if __name__ == "__main__":
    asyncio.run(main())