"""LangGraph implementation of the notebook's daily digest pipeline."""

import logging
import operator
import time
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Annotated, Any, TypedDict

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from common import TrendItem
from config import GOOGLE_API_KEY, GOOGLE_API_KEY_2
from preprocessing import final_preprocess

log = logging.getLogger(__name__)

CLEANER_ONLY_PROMPT = """
You are a strict, high-efficiency data-cleaning and text-compaction step.
Do NOT summarize into a digest or lose any factual value. Clean and reduce the raw text as much as possible while keeping every single meaningful fact intact.

Rules:
- Reduce text length aggressively by removing filler phrases, fluff, marketing hype, repetition, boilerplate, ads, sponsors, cookie/login prompts, navigation/footer text, and reference/footnote junk.
- Keep ALL real facts, numbers, benchmarks, dates, versions, CVEs, model/tool/company names, URLs/links, and core technical/business details intact.
- Translate non-English text to English if needed.
- Return ONLY clean, compact, readable plain text (no markdown fences or commentary).
- Do not invent or assume any information.
"""

BATCH_SUMMARIZER_PROMPT = """
You are a senior Tech & AI editor writing detailed, high-signal technical notes.
Process ALL items provided in this batch into structured, comprehensive entries.

Rules:
- Cover EVERY SINGLE item in the batch - do NOT skip or drop any item.
- Write a rich, self-explanatory headline for each item so the reader immediately understands the core news/breakthrough just from the title.
- Do NOT write short 1-line summaries. Expand into clear, thorough details covering what happened, how it works, benchmarks/numbers, versions, and practical impact.
- Preserve every item's exact URL as `[Read source](<exact_url>)`.
- Do not invent any facts.

Format every item exactly like this:
### <Informative, Self-Explanatory Headline>
- **Source:** <source> | **Link:** [Read source](<exact_url>)
- **What Happened:** <2-3 detailed sentences explaining the core announcement, release, paper, or incident>
- **Key Technical Details & Numbers:** <Specific metrics, architecture details, CVEs, benchmarks, versions, pricing, or implementation facts>
- **Why It Matters:** <1-2 sentences on real-world impact for developers, researchers, or businesses>
"""

FINAL_MERGE_PROMPT = """
You are a senior Tech & AI editor compiling a comprehensive, easy-to-read daily Tech & AI digest.
Combine all batch entries below into ONE cohesive, cleanly formatted report.

Rules:
- Keep ALL items from the batch summaries - do NOT drop lower-scored or later items.
- Make every item's `###` headline descriptive and informative enough that reading the headline alone reveals half the story.
- Keep the full detailed breakdown under every headline (do NOT compress items into tiny one-liners).
- Group related items logically and put the biggest developments first inside each section.
- Preserve every item's exact link `[Read source](<exact_url>)`.
- Do not invent facts.

Organize the entire digest into these exact sections with clear visual spacing:

# Daily Tech & AI Trend Digest

## Executive Overview
- <3-5 bullet points highlighting the biggest themes across today's items>

---

## 1. Breaking News & Industry Moves
<All news/business/policy items in the detailed `### Headline` + bullets format>

## 2. AI Research & Papers
<All research papers in the detailed `### Headline` + bullets format>

## 3. Tools, Models & Open-Source Releases
<All GitHub repos, models, and developer tools in the detailed `### Headline` + bullets format>

## 4. Engineering Deep Dives & Cybersecurity
<All systems engineering posts, vulnerabilities, malware, and security advisories in the detailed `### Headline` + bullets format>
"""


class DigestState(TypedDict):
    items: list[dict[str, Any]]
    cleaned_items: Annotated[list[dict[str, Any]], operator.add]
    final_digest: str


class ItemState(TypedDict):
    item: dict[str, Any]


def _extract_text(response: Any) -> str:
    content = response.content
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") != "thinking":
                if "text" in block:
                    parts.append(str(block["text"]))
        return "\n".join(parts)
    return str(content)


def _save_digest(digest_text: str, total_items: int) -> Path:
    output_dir = Path(__file__).resolve().parents[1] / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    base_path = output_dir / "final_digest.txt"
    output_path = base_path
    counter = 1
    while output_path.exists():
        output_path = output_dir / f"final_digest_{counter}.txt"
        counter += 1

    header = (
        "DAILY TECH & AI TREND DIGEST\n"
        f"Generated (UTC): {datetime.now(timezone.utc).isoformat()}\n"
        f"Total Items Processed: {total_items}\n"
        f"{'=' * 80}\n\n"
    )
    output_path.write_text(header + digest_text, encoding="utf-8")
    return output_path


@lru_cache(maxsize=1)
def _build_graph():
    if not GOOGLE_API_KEY:
        raise RuntimeError(
            "Set GOOGLE_API_KEY or GEMINI_API_KEY in the project .env file"
        )
    if not GOOGLE_API_KEY_2:
        raise RuntimeError(
            "Set GOOGLE_API_KEY_2 or google_api_key2 in the project .env file"
        )

    cleaner_model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        google_api_key=GOOGLE_API_KEY,
    )
    final_llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.2,
        google_api_key=GOOGLE_API_KEY_2,
    )

    def preprocess_step(state: DigestState) -> dict[str, Any]:
        return {"items": final_preprocess(state.get("items", []))}

    def fan_out(state: DigestState) -> str | list[Send]:
        items = state.get("items", [])
        if not items:
            return "combine"
        return [Send("cleaner_llm", {"item": item}) for item in items]

    def cleaner_node(state: ItemState) -> dict[str, Any]:
        item = state["item"]
        raw_input = (
            f"Title: {item.get('title', '')}\n"
            f"Source: {item.get('source', '')}\n"
            f"URL: {item.get('url', '')}\n\n"
            f"{item.get('content', '')}"
        )
        try:
            response = cleaner_model.invoke(
                [
                    SystemMessage(content=CLEANER_ONLY_PROMPT),
                    HumanMessage(content=raw_input),
                ]
            )
            clean_content = _extract_text(response).strip()
        except Exception:
            log.exception(
                "Could not clean item %r; using its collected content",
                item.get("title", ""),
            )
            clean_content = str(item.get("content", "")).strip()

        return {
            "cleaned_items": [
                {
                    "title": item.get("title", ""),
                    "source": item.get("source", ""),
                    "url": item.get("url", ""),
                    "score": item.get("score", 0),
                    "published_at": item.get("published_at", ""),
                    "clean_content": clean_content,
                }
            ]
        }

    def combine(state: DigestState) -> dict[str, str]:
        cleaned_items = state.get("cleaned_items") or []
        if not cleaned_items:
            return {"final_digest": "No cleaned items available to summarize."}

        sorted_items = sorted(
            cleaned_items,
            key=lambda item: item.get("score", 0),
            reverse=True,
        )
        batches = [
            sorted_items[index : index + 8]
            for index in range(0, len(sorted_items), 8)
        ]
        batch_summaries = []

        for index, batch in enumerate(batches, start=1):
            batch_text = "\n\n".join(
                f"Title: {item['title']}\n"
                f"Source: {item['source']} | Score: {item.get('score', 0)}\n"
                f"URL: {item['url']}\n"
                f"Cleaned Content:\n{item['clean_content']}"
                for item in batch
            )
            if len(batch_text) > 16000:
                batch_text = batch_text[:16000]

            log.info(
                "Summarizing batch %s/%s (%s items)",
                index,
                len(batches),
                len(batch),
            )
            response = final_llm.invoke(
                [
                    SystemMessage(content=BATCH_SUMMARIZER_PROMPT),
                    HumanMessage(content=batch_text),
                ]
            )
            batch_summaries.append(_extract_text(response).strip())
            if index < len(batches):
                time.sleep(2)

        if len(batch_summaries) == 1:
            final_text = batch_summaries[0]
        else:
            log.info("Merging %s digest batches", len(batch_summaries))
            time.sleep(2)
            merged_input = "\n\n---\n\n".join(batch_summaries)
            response = final_llm.invoke(
                [
                    SystemMessage(content=FINAL_MERGE_PROMPT),
                    HumanMessage(content=merged_input),
                ]
            )
            final_text = _extract_text(response).strip()

        saved_path = _save_digest(final_text, total_items=len(sorted_items))
        log.info("Saved digest to %s", saved_path)
        return {"final_digest": final_text}

    builder = StateGraph(DigestState)
    builder.add_node("preprocess", preprocess_step)
    builder.add_node("cleaner_llm", cleaner_node)
    builder.add_node("combine", combine)
    builder.add_edge(START, "preprocess")
    builder.add_conditional_edges("preprocess", fan_out, ["cleaner_llm", "combine"])
    builder.add_edge("cleaner_llm", "combine")
    builder.add_edge("combine", END)
    return builder.compile()


def run_digest(items: list[TrendItem | dict[str, Any]]) -> dict[str, Any]:
    """Run preprocessing and the notebook's LangGraph digest workflow."""
    serializable_items = [
        item.model_dump(mode="json") if isinstance(item, TrendItem) else item
        for item in items
    ]
    return _build_graph().invoke(
        {
            "items": serializable_items,
            "cleaned_items": [],
            "final_digest": "",
        },
        config={"max_concurrency": 5},
    )
