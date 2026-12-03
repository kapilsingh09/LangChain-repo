# ===== File: collectors/hf.py =====
"""Hugging Face collectors: daily papers and trending models."""

import asyncio

from common import RT, clean_markdown, clean_text, get, make_client, make_item

HF_API = "https://huggingface.co/api"


async def collect_papers(cfg: dict) -> list[dict]:
    """Top daily papers by upvotes. The abstract is the content (no page fetch needed)."""
    async with make_client() as client:
        resp = await get(client, f"{HF_API}/daily_papers")
        entries = resp.json()

    entries.sort(key=lambda e: e.get("paper", {}).get("upvotes", 0), reverse=True)

    items = []
    for entry in entries[: cfg["limit"]]:
        p = entry.get("paper", {})
        upvotes = p.get("upvotes", 0)
        items.append(make_item(
            source="hf_papers",
            source_id=p.get("id", ""),
            title=p.get("title", ""),
            url=f"https://huggingface.co/papers/{p.get('id', '')}",
            score=upvotes,
            metrics={"upvotes": upvotes},
            published_at=p.get("publishedAt", ""),
            content=clean_text(p.get("summary") or "", RT["fetch_max_chars"]),
        ))
    return items


async def _build_model(client, m: dict, fetch_readme: bool) -> dict:
    model_id = m.get("id", "")
    tags = m.get("tags") or []
    fallback = f"Task: {m.get('pipeline_tag') or 'N/A'} | Tags: {', '.join(tags[:10])}"

    readme = ""
    if fetch_readme:
        try:
            r = await get(client, f"https://huggingface.co/{model_id}/raw/main/README.md")
            readme = clean_markdown(r.text, RT["fetch_max_chars"])
        except Exception:
            pass  # many models have no README; the fallback line is used

    return make_item(
        source="hf_models",
        source_id=model_id,
        title=model_id,
        url=f"https://huggingface.co/{model_id}",
        score=m.get("likes", 0),
        metrics={
            "likes": m.get("likes", 0),
            "downloads": m.get("downloads", 0),
            "trending_score": m.get("trendingScore", 0),
        },
        topics=tags[:10],
        published_at=m.get("createdAt", ""),
        description=fallback,
        content=readme or fallback,
    )


async def collect_models(cfg: dict) -> list[dict]:
    """Trending models. README is optional (cfg['fetch_readme'])."""
    async with make_client() as client:
        resp = await get(
            client, f"{HF_API}/models",
            params={"sort": "trendingScore", "direction": -1, "limit": cfg["limit"]},
        )
        models = resp.json()
        return list(await asyncio.gather(
            *(_build_model(client, m, cfg.get("fetch_readme", True)) for m in models)
        ))