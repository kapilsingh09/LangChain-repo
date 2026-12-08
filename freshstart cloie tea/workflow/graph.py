"""Construction and caching of the daily digest LangGraph."""

import logging
from functools import lru_cache

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from config import GOOGLE_API_KEY, GOOGLE_API_KEY_2
from workflow.nodes import (
    create_cleaner_node,
    create_combine_node,
    preprocess_step,
)
from workflow.state import DigestState

log = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def build_graph():
    if not GOOGLE_API_KEY:
        raise RuntimeError(
            "Set GOOGLE_API_KEY or GEMINI_API_KEY in the project .env file"
        )
    if not GOOGLE_API_KEY_2:
        raise RuntimeError(
            "Set GOOGLE_API_KEY_2 or google_api_key2 in the project .env file"
        )

    cleaner_model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        timeout=60,
        max_retries=2,
        google_api_key=GOOGLE_API_KEY,
    )
    final_llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.2,
        timeout=60,
        max_retries=2,
        google_api_key=GOOGLE_API_KEY_2,
    )

    def fan_out(state: DigestState) -> str | list[Send]:
        items = state.get("items", [])
        if not items:
            return "combine"
        return [Send("cleaner_llm", {"item": item}) for item in items]

    builder = StateGraph(DigestState)
    builder.add_node("preprocess", preprocess_step)
    builder.add_node("cleaner_llm", create_cleaner_node(cleaner_model))
    builder.add_node("combine", create_combine_node(final_llm))
    builder.add_edge(START, "preprocess")
    builder.add_conditional_edges("preprocess", fan_out, ["cleaner_llm", "combine"])
    builder.add_edge("cleaner_llm", "combine")
    builder.add_edge("combine", END)
    return builder.compile()
