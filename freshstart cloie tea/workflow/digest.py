"""Public entry point for running the daily digest workflow."""

from collections.abc import Callable, Sequence
from typing import Any

from common import TrendItem
from workflow.graph import build_graph


def run_digest(
    items: Sequence[TrendItem | dict[str, Any]],
    on_digest_chunk: Callable[[str], None] | None = None,
    on_progress: Callable[[str, bool], None] | None = None,
) -> dict[str, Any]:
    """Run preprocessing and the notebook's LangGraph digest workflow."""
    serializable_items = [
        item.model_dump(mode="json") if isinstance(item, TrendItem) else item
        for item in items
    ]
    return build_graph().invoke(
        {
            "items": serializable_items,
            "cleaned_items": [],
            "final_digest": "",
        },
        config={
            "max_concurrency": 5,
            "configurable": {
                "on_digest_chunk": on_digest_chunk,
                "on_progress": on_progress,
            },
        },
    )
