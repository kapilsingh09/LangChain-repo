# ===== File: collectors/hf.py =====
"""Hugging Face collectors: daily papers and trending models."""

import asyncio

from common import RT, TrendItem, clean_markdown, clean_text, get, make_client, make_item

HF_API = "https://huggingface.co/api"


async def collect_papers(cfg: dict) -> list[TrendItem]:
    """Top daily papers by upvotes. The abstract is the content (no page fetch needed)."""
    async with make_client() as client:
        resp = await get(client, f"{HF_API}/daily_papers")
        entries = resp.json()

    entries.sort(key=lambda e: e.get("paper", {}).get("upvotes", 0), reverse=True)

    items: list[TrendItem] = []
    for entry in entries[: cfg["limit"]]:
        p = entry.get("paper", {})
        upvotes = p.get("upvotes")
        items.append(make_item(
            source="hf_papers",
            source_id=p.get("id", ""),
            title=p.get("title", ""),
            url=f"https://huggingface.co/papers/{p['id']}" if p.get("id") else None,
            score=upvotes,
            metrics={"upvotes": upvotes},
            published_at=p.get("publishedAt", ""),
            description=p.get("summary"),
            content=clean_text(p.get("summary") or "", RT["fetch_max_chars"]),
        ))
    return items


async def _build_model(client, m: dict, fetch_readme: bool) -> TrendItem:
    model_id = m.get("id", "")
    tags = m.get("tags") or []
    fallback = " | ".join(
        value for value in (
            f"Task: {m['pipeline_tag']}" if m.get("pipeline_tag") else "",
            f"Tags: {', '.join(tags[:10])}" if tags else "",
        ) if value
    ) or None

    readme = ""
    if fetch_readme and model_id:
        try:
            r = await get(client, f"https://huggingface.co/{model_id}/raw/main/README.md")
            readme = clean_markdown(r.text, RT["fetch_max_chars"])
        except Exception:
            pass  # many models have no README; the fallback line is used

    return make_item(
        source="hf_models",
        source_id=model_id,
        title=model_id,
        url=f"https://huggingface.co/{model_id}" if model_id else None,
        score=m.get("likes"),
        metrics={
            "likes": m.get("likes"),
            "downloads": m.get("downloads"),
            "trending_score": m.get("trendingScore"),
        },
        topics=tags[:10],
        published_at=m.get("createdAt", ""),
        description=fallback,
        content=readme or fallback,
    )


async def collect_models(cfg: dict) -> list[TrendItem]:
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