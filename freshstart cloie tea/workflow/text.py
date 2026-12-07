"""Text handling helpers for LLM responses."""

from typing import Any


def extract_text(response: Any) -> str:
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
