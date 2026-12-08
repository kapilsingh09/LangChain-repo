"""Public entry point for running the daily digest workflow."""

import asyncio

from collections.abc import Callable, Sequence
from pathlib import Path
import sys
from typing import Any

if __package__ in (None, ""):
    project_root = str(Path(__file__).resolve().parents[1])
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

from common import TrendItem
from workflow.graph import build_graph
from workflow.storage import save_digest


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
    if not serializable_items:
        message = "No collected items available to summarize."
        saved_path = save_digest(message, total_items=0)
        if on_progress is not None:
            on_progress(f"{message} Saved to {saved_path}.", True)
        return {
            "items": [],
            "cleaned_items": [],
            "final_digest": message,
        }

    return build_graph().invoke(
        {
            "items": serializable_items,
            "cleaned_items": [],
            "final_digest": "",
        },
        config={
            "max_concurrency": 3,
            "configurable": {
                "on_digest_chunk": on_digest_chunk,
                "on_progress": on_progress,
            },
        },
    )


if __name__ == "__main__":
    async def main() -> None:
        from merger import collect_all

        async def collection_progress(message: str, completed: bool) -> None:
            phase = "done" if completed else "progress"
            print(f"[collection:{phase}] {message}", flush=True)

        def digest_progress(message: str, completed: bool) -> None:
            phase = "done" if completed else "progress"
            print(f"[digest:{phase}] {message}", flush=True)

        items = await collect_all(progress_callback=collection_progress)
        print(f"Collected {len(items)} items; starting digest.", flush=True)
        result = run_digest(items, on_progress=digest_progress)
        print(result.get("final_digest", "No digest was generated."))

    asyncio.run(main())