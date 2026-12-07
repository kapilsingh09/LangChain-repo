# ===== File: config.py =====
"""
Single control panel for the whole pipeline.
Change values here only; no other file needs editing to change behaviour.
"""

import os
import re
from pathlib import Path


def _load_env_file() -> None:
    """Load project-local .env values without overriding the process environment."""
    env_file = Path(__file__).with_name(".env")
    if not env_file.is_file():
        return

    for line_number, raw_line in enumerate(
        env_file.read_text(encoding="utf-8").splitlines(), start=1
    ):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].lstrip()

        name, separator, value = line.partition("=")
        name = name.strip()
        if not separator or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            continue

        value = value.strip()
        if value.startswith(("'", '"')):
            quote = value[0]
            if len(value) < 2 or value[-1] != quote:
                raise ValueError(f"Unclosed quote in .env on line {line_number}")
            value = value[1:-1]
        else:
            value = re.split(r"\s+#", value, maxsplit=1)[0].rstrip()

        os.environ.setdefault(name, value)


_load_env_file()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
GROQ_API_KEY = (
    os.getenv("GROQ_API_KEY") or os.getenv("API_KEY_GROQ", "")
).strip()
GOOGLE_API_KEY_2 = (
    os.getenv("GOOGLE_API_KEY_2")
    or os.getenv("GOOGLE_API_KEY2")
    or os.getenv("google_api_key2", "")
).strip()
GOOGLE_API_KEY = (
    os.getenv("GOOGLE_API_KEY")
    or os.getenv("GEMINI_API_KEY")
    or os.getenv("GEMNI_API_KEY", "")
).strip()

CONFIG = {
    # ---------- network behaviour shared by every collector ----------
    "runtime": {
        "user_agent": "Mozilla/5.0 (compatible; TrendDiscoveryAgent/1.0)",
        "timeout_seconds": 20,
        "max_concurrent_requests": 5,   # global cap across ALL collectors
        "retries": 2,                   # retries on 429 / 5xx / network errors
        "fetch_max_chars": 8000,        # max article chars stored per item
    },

    # ---------- everything that decides how many tokens reach the LLM ----------
    "llm_cost": {
        "chars_per_item": 3000,         # text sent to LLM per item (~750 tokens)
        "max_items_total": 25,          # hard cap on items per run
        "max_items_per_source": 5,      # stops one source from dominating
        "min_content_chars": 200,       # drop items with almost no text
        "max_age_hours": 48,            # None = disable age filter
        "age_filter_exempt_sources": ["github", "hf_models"],  # "new repo/model" is still news
        "skip_seen": True,              # never send the same URL to the LLM twice
        "mark_seen": True,              # set False while testing so reruns are not empty
        "seen_cache_file": "output/seen_urls.json",
        "seen_ttl_days": 14,
    },

    # ---------- output files ----------
    "output": {
        "folder": "output",
        "save_full_json": True,         # everything collected (for debugging)
        "save_llm_payload": True,       # trimmed list to feed the LLM
    },

    # ---------- one block per source: flip "enabled" to turn it on/off ----------
    "sources": {
        "hf_papers":  {"enabled": False, "limit": 5},
        "hf_models":  {"enabled": False, "limit": 5, "fetch_readme": True},
        "lobsters":   {"enabled": False, "limit": 5, "extract_buffer": 3},
        "github":     {"enabled": True, "limit": 5, "extract_buffer": 5,
                       "min_stars": 100, "days_back": 7},
        "hackernews": {"enabled": True, "limit": 5, "candidates": 30,
                       "extract_buffer": 5, "min_points": 100},

        # All RSS feeds share one generic collector. Add a feed = add one block.
        "rss": {
            "enabled": False,
            "feeds": {
                "ars_technica": {
                    "enabled": True, "label": "Ars Technica",
                    "url": "https://feeds.arstechnica.com/arstechnica/index",
                    "limit": 5, "buffer": 5, "fetch_full_text": True,
                },
                "techcrunch": {
                    "enabled": True, "label": "TechCrunch",
                    "url": "https://techcrunch.com/feed/",
                    "limit": 5, "buffer": 5, "fetch_full_text": True,
                },
                "the_hacker_news": {
                    "enabled": True, "label": "The Hacker News (Security)",
                    "url": "https://feeds.feedburner.com/TheHackersNews",
                    "limit": 5, "buffer": 5, "fetch_full_text": True,
                },
                # AI lab feeds: RSS summary only (cheaper, no page fetch)
                "openai_news": {
                    "enabled": True, "label": "OpenAI News",
                    "url": "https://openai.com/news/rss.xml",
                    "limit": 3, "buffer": 0, "fetch_full_text": False,
                },
                "google_ai": {
                    "enabled": True, "label": "Google AI Blog",
                    "url": "https://blog.google/innovation-and-ai/technology/ai/rss/",
                    "limit": 3, "buffer": 0, "fetch_full_text": False,
                },
                "verge_ai": {
                    "enabled": True, "label": "The Verge AI",
                    "url": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
                    "limit": 3, "buffer": 0, "fetch_full_text": False,
                },
            },
        },
    },
}