import asyncio
import json
import re
from collections.abc import Awaitable, Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal

from . import (
    collect_ars_technica,
    collect_github_repos,
    collect_hackernews,
    collect_hf_daily_papers,
    collect_hf_trending_models,
    collect_lobsters,
    collect_rss_feeds,
    collect_techcrunch,
    collect_the_hacker_news,
)

Collector = Callable[[], Awaitable[list[dict[str, Any]]]]
OutputFormat = Literal["txt", "md"]

COLLECTORS: tuple[tuple[str, Collector], ...] = (
    ("Ars Technica", collect_ars_technica),
    ("GitHub repositories", lambda: collect_github_repos(save_to_db=False)),
    ("Hacker News", lambda: collect_hackernews(save_to_db=False)),
    ("Hugging Face daily papers", collect_hf_daily_papers),
    ("Hugging Face trending models", collect_hf_trending_models),
    ("Lobsters", collect_lobsters),
    ("RSS feeds", collect_rss_feeds),
    ("TechCrunch", collect_techcrunch),
    ("The Hacker News", collect_the_hacker_news),
)

CONTENT_FIELDS = {"article_text", "content", "description", "readme"}


def _get_output_path(output_format: OutputFormat, base_name: str = "merge_collectors_res") -> Path:
    """Return a non-overwriting Path with the chosen extension (.txt or .md)."""
    ext = f".{output_format}"
    base_path = Path(__file__).with_name(f"{base_name}{ext}")
    output_path = base_path
    counter = 1

    while output_path.exists():
        output_path = base_path.with_name(f"{base_name}_{counter}{ext}")
        counter += 1

    return output_path


def _format_value(value: Any) -> str:
    if isinstance(value, str):
        return value.replace("\n", " ").replace("\r", " ")
    return json.dumps(value, ensure_ascii=False, default=str)


def _code_block(text: str) -> str:
    longest_backtick_run = max(
        (len(run) for run in re.findall(r"`+", text)),
        default=0,
    )
    fence = "`" * max(3, longest_backtick_run + 1)
    return f"{fence}\n{text}\n{fence}"


def render_markdown(
    results: list[tuple[str, list[dict[str, Any]]]],
    failures: list[tuple[str, Exception]],
) -> str:
    lines = [
        "# Collected stories and resources",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
    ]

    for collector_name, items in results:
        lines.extend((f"## {collector_name} ({len(items)} items)", ""))
        if not items:
            lines.extend(("_No items returned._", ""))
            continue

        for index, item in enumerate(items, start=1):
            title = item.get("title") or item.get("name") or f"Item {index}"
            title = str(title).replace("\n", " ").replace("\r", " ")
            lines.extend((f"### {index}. {title}", ""))

            for key, value in item.items():
                if key in CONTENT_FIELDS and isinstance(value, str) and value:
                    lines.extend((f"#### {key.replace('_', ' ').title()}", "", _code_block(value), ""))
                else:
                    lines.append(f"- **{key}:** {_format_value(value)}")
            lines.append("")

    if failures:
        lines.extend(("## Collector errors", ""))
        for collector_name, error in failures:
            lines.append(f"- **{collector_name}:** {type(error).__name__}: {error}")
        lines.append("")

    return "\n".join(lines)


def render_text(
    results: list[tuple[str, list[dict[str, Any]]]],
    failures: list[tuple[str, Exception]],
) -> str:
    total_items = sum(len(items) for _, items in results)
    lines = [
        "=" * 80,
        "COLLECTED STORIES AND RESOURCES",
        f"Generated (UTC): {datetime.now(timezone.utc).isoformat()}",
        f"Total Items: {total_items} | Failed APIs: {len(failures)}",
        "=" * 80,
        "",
    ]

    for collector_name, items in results:
        lines.extend((
            "#" * 80,
            f"SECTION: {collector_name.upper()} ({len(items)} items)",
            "#" * 80,
            "",
        ))
        if not items:
            lines.extend(("No items returned.", ""))
            continue

        for index, item in enumerate(items, start=1):
            lines.append(f"--- [{collector_name.upper()} #{index}] ---")

            # Print short metadata first, then long content blocks
            content_sections: list[tuple[str, str]] = []
            for key, value in item.items():
                if key in CONTENT_FIELDS and isinstance(value, str) and value:
                    content_sections.append((key.replace("_", " ").title(), value))
                else:
                    label = key.replace("_", " ").title()
                    lines.append(f"{label}: {_format_value(value)}")

            for label, text in content_sections:
                lines.extend(("", f"{label}:", text))

            lines.append("")

    if failures:
        lines.extend((
            "#" * 80,
            f"COLLECTOR / API ERRORS ({len(failures)})",
            "#" * 80,
            "",
        ))
        for collector_name, error in failures:
            lines.append(f"- [{collector_name}] {type(error).__name__}: {error}")
        lines.append("")

    return "\n".join(lines)


async def collect_and_save(
    output_format: OutputFormat = "txt",
    output_path: Path | None = None,
) -> dict[str, Any]:
    """
    Fetch all configured collectors concurrently and save to .txt or .md.

    Args:
        output_format: "txt" (default) or "md".
        output_path: Optional custom file path. If omitted, auto-increments
                     merge_collectors_res.<ext> next to this script.
    """
    fmt = output_format.lower().lstrip(".")
    if fmt == "text":
        fmt = "txt"
    elif fmt == "markdown":
        fmt = "md"

    if fmt not in ("txt", "md"):
        raise ValueError(f"Unsupported output_format '{output_format}'. Use 'txt' or 'md'.")

    collector_names = [name for name, _ in COLLECTORS]
    collector_calls = [collector() for _, collector in COLLECTORS]
    collected = await asyncio.gather(*collector_calls, return_exceptions=True)

    results: list[tuple[str, list[dict[str, Any]]]] = []
    failures: list[tuple[str, Exception]] = []

    print("\n--- Collector Status ---")
    for name, result in zip(collector_names, collected):
        if isinstance(result, BaseException):
            if isinstance(result, Exception):
                failures.append((name, result))
                print(f"[ERROR] {name} -> {type(result).__name__}: {result}")
                continue
            raise result
        results.append((name, result))
        print(f"[OK]    {name} -> {len(result)} items")

    rendered = (
        render_text(results, failures)
        if fmt == "txt"
        else render_markdown(results, failures)
    )

    final_path = output_path or _get_output_path(fmt)
    final_path.parent.mkdir(parents=True, exist_ok=True)
    final_path.write_text(rendered, encoding="utf-8")

    total = sum(len(items) for _, items in results)
    print(f"\nSaved {total} items to {final_path}")

    if failures:
        failed_names = ", ".join(name for name, _ in failures)
        print(f"Failed API(s) ({len(failures)}): {failed_names}")

    return {
        "format": fmt,
        "output_path": str(final_path),
        "total": total,
        "counts": {name: len(items) for name, items in results},
        "errors": {name: f"{type(err).__name__}: {err}" for name, err in failures},
    }


if __name__ == "__main__":
    # Change to "md" if you want Markdown instead of plain text
    asyncio.run(collect_and_save(output_format="txt"))