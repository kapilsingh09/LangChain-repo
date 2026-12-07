"""FastMCP interface to the existing AI trend discovery workflow."""

import asyncio
from collections import Counter
from typing import Any

from fastmcp import Context, FastMCP

from merger import collect_all
from workflow.digest import run_digest

mcp = FastMCP(name="Cloie Tea Trend Digest")


@mcp.tool
async def generate_daily_digest(ctx: Context) -> dict[str, Any]:
    """Collect current technology trends and return the generated daily digest."""
    progress = 0

    async def report_progress(message: str, completed: bool) -> None:
        nonlocal progress
        if completed:
            progress += 1
        await ctx.report_progress(progress=progress, message=message)

    await report_progress("Starting trend collection...", False)
    items = await collect_all(progress_callback=report_progress)
    await ctx.report_progress(
        progress=progress,
        message=(
            f"Collection completed: {len(items)} items. "
            "Cleaning and preprocessing will begin."
        ),
    )

    loop = asyncio.get_running_loop()
    workflow_updates: asyncio.Queue[tuple[str, bool] | None] = asyncio.Queue()

    def on_progress(message: str, completed: bool) -> None:
        loop.call_soon_threadsafe(
            workflow_updates.put_nowait, (message, completed)
        )

    def generate() -> dict[str, Any]:
        try:
            return run_digest(items, on_progress=on_progress)
        finally:
            loop.call_soon_threadsafe(workflow_updates.put_nowait, None)

    generation = asyncio.create_task(asyncio.to_thread(generate))
    while True:
        update = await workflow_updates.get()
        if update is None:
            break
        await report_progress(*update)

    result = await generation
    digest = result.get("final_digest", "")
    processed_items = result.get("cleaned_items", [])
    source_counts = Counter(item.source for item in items)
    return {
        "digest": digest,
        "metadata": {
            "collected_items": len(items),
            "preprocessed_items": len(result.get("items", [])),
            "processed_items": len(processed_items),
            "source_counts": dict(source_counts),
            "digest_characters": len(digest),
        },
    }



if __name__ == "__main__":
    mcp.run()
