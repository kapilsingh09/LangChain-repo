"""HTTP API for generating and streaming the daily technology digest."""

import asyncio
import json
import logging
from collections.abc import AsyncIterator
from pathlib import Path
import sys
from typing import Any

from fastapi import FastAPI
from fastapi.responses import StreamingResponse

if __package__ in (None, ""):
    project_root = str(Path(__file__).resolve().parents[1])
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

from merger import collect_all
from workflow.digest import run_digest

app = FastAPI(title="Cloie Tea Digest API")
log = logging.getLogger(__name__)


def _event(event_name: str, data: Any) -> str:
    return f"event: {event_name}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


async def _digest_events() -> AsyncIterator[str]:
    try:
        yield _event("status", "Collecting trend data")
        items = await collect_all()
        yield _event("status", f"Collected {len(items)} items; generating digest")

        loop = asyncio.get_running_loop()
        digest_chunks: asyncio.Queue[str | None] = asyncio.Queue()

        def on_digest_chunk(chunk: str) -> None:
            loop.call_soon_threadsafe(digest_chunks.put_nowait, chunk)

        def generate_digest() -> dict[str, Any]:
            try:
                return run_digest(items, on_digest_chunk=on_digest_chunk)
            finally:
                loop.call_soon_threadsafe(digest_chunks.put_nowait, None)

        generation = asyncio.create_task(asyncio.to_thread(generate_digest))
        streamed_digest = False
        while True:
            chunk = await digest_chunks.get()
            if chunk is None:
                break
            streamed_digest = True
            yield _event("digest", chunk)

        result = await generation
        digest = result.get("final_digest", "No digest was generated.")
        if digest and not streamed_digest:
            yield _event("digest", digest)

        yield _event(
            "done",
            {
                "items_processed": len(result.get("cleaned_items", [])),
                "characters": len(digest),
            },
        )
    except Exception:
        log.exception("Digest generation failed")
        yield _event(
            "error",
            "Digest generation failed. Check the server logs for details.",
        )


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Cloie Tea digest API. GET /today-digest for a streamed digest."}


@app.get("/today-digest")
async def today_digest() -> StreamingResponse:
    return StreamingResponse(
        _digest_events(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("server.main:app", host="0.0.0.0", port=8000, reload=True)
