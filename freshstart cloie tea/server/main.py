"""HTTP API for generating and streaming the daily technology digest."""

import asyncio
import json
import logging
from collections.abc import AsyncIterator
from typing import Any

from fastapi import FastAPI
from fastapi.responses import StreamingResponse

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

        result = await asyncio.to_thread(run_digest, items)
        digest = result.get("final_digest", "No digest was generated.")
        for offset in range(0, len(digest), 512):
            yield _event("digest", digest[offset : offset + 512])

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
