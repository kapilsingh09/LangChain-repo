"""Persistence helpers for generated digests."""

from datetime import datetime, timezone
from pathlib import Path


def save_digest(digest_text: str, total_items: int) -> Path:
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
