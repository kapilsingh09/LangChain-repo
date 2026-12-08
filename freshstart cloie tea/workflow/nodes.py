"""Node implementations for the daily digest graph."""

import logging
import time
from typing import Any

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig

from preprocessing import final_preprocess
from workflow.prompts import (
    BATCH_SUMMARIZER_PROMPT,
    CLEANER_ONLY_PROMPT,
    FINAL_MERGE_PROMPT,
)
from workflow.state import DigestState, ItemState
from workflow.storage import save_digest
from workflow.text import extract_text

log = logging.getLogger(__name__)


def report_progress(config: RunnableConfig, message: str, completed: bool) -> None:
    callback = config.get("configurable", {}).get("on_progress")
    if callback is not None:
        callback(message, completed)


def preprocess_step(
    state: DigestState, config: RunnableConfig
) -> dict[str, Any]:
    raw_items = state.get("items", [])
    report_progress(config, "Cleaning and standardizing collected items...", False)
    items = final_preprocess(raw_items)
    report_progress(
        config,
        f"Preprocessing retained {len(items)} of {len(raw_items)} collected items.",
        True,
    )
    return {"items": items}


def create_cleaner_node(
    cleaner_model: Any,
):
    def cleaner_node(state: ItemState, config: RunnableConfig) -> dict[str, Any]:
        item = state["item"]
        report_progress(
            config,
            f"Cleaning item: {item.get('title', 'untitled item')}",
            False,
        )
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
            clean_content = extract_text(response).strip()
        except Exception:
            log.exception(
                "Could not clean item %r; using its collected content",
                item.get("title", ""),
            )
            clean_content = str(item.get("content", "")).strip()

        report_progress(
            config,
            f"Finished cleaning: {item.get('title', 'untitled item')}",
            True,
        )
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

    return cleaner_node


def create_combine_node(final_llm: Any):
    def combine(state: DigestState, config: RunnableConfig) -> dict[str, str]:
        cleaned_items = state.get("cleaned_items") or []
        if not cleaned_items:
            message = "No cleaned items available to summarize."
            saved_path = save_digest(message, total_items=0)
            report_progress(
                config,
                f"{message} Saved to {saved_path}.",
                True,
            )
            return {"final_digest": message}

        sorted_items = sorted(
            cleaned_items,
            key=lambda item: item.get("score", 0),
            reverse=True,
        )
        batches = [
            sorted_items[index : index + 8]
            for index in range(0, len(sorted_items), 8)
        ]

        def batch_text(batch: list[dict[str, Any]]) -> str:
            text = "\n\n".join(
                f"Title: {item['title']}\n"
                f"Source: {item['source']} | Score: {item.get('score', 0)}\n"
                f"URL: {item['url']}\n"
                f"Cleaned Content:\n{item['clean_content']}"
                for item in batch
            )
            return text[:16000]

        def stream_final(messages: list[Any]) -> str:
            chunks = []
            on_digest_chunk = config.get("configurable", {}).get("on_digest_chunk")
            for response_chunk in final_llm.stream(messages):
                text = extract_text(response_chunk)
                if text:
                    chunks.append(text)
                    if on_digest_chunk is not None:
                        on_digest_chunk(text)
            return "".join(chunks)

        if len(batches) == 1:
            report_progress(config, "Generating the daily digest...", False)
            final_text = stream_final(
                [
                    SystemMessage(content=BATCH_SUMMARIZER_PROMPT),
                    HumanMessage(content=batch_text(batches[0])),
                ]
            )
        else:
            batch_summaries = []
            for index, batch in enumerate(batches, start=1):
                text = batch_text(batch)
                log.info(
                    "Summarizing batch %s/%s (%s items)",
                    index,
                    len(batches),
                    len(batch),
                )
                report_progress(
                    config,
                    f"Summarizing digest batch {index}/{len(batches)}...",
                    False,
                )
                response = final_llm.invoke(
                    [
                        SystemMessage(content=BATCH_SUMMARIZER_PROMPT),
                        HumanMessage(content=text),
                    ]
                )
                batch_summaries.append(extract_text(response).strip())
                report_progress(
                    config,
                    f"Summarized digest batch {index}/{len(batches)}.",
                    True,
                )
                if index < len(batches):
                    time.sleep(2)

            log.info("Merging %s digest batches", len(batch_summaries))
            time.sleep(2)
            merged_input = "\n\n---\n\n".join(batch_summaries)
            report_progress(config, "Generating the final daily digest...", False)
            final_text = stream_final(
                [
                    SystemMessage(content=FINAL_MERGE_PROMPT),
                    HumanMessage(content=merged_input),
                ]
            )

        saved_path = save_digest(final_text, total_items=len(sorted_items))
        log.info("Saved digest to %s", saved_path)
        report_progress(
            config,
            f"Digest generation completed. Saved to {saved_path}.",
            True,
        )
        return {"final_digest": final_text}

    return combine
