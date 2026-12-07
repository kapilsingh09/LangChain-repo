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

        items = await collect_all()
        result = run_digest(items)
        print(result.get("final_digest", "No digest was generated."))

    asyncio.run(main())