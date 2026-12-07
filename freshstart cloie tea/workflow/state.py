"""State types shared by the digest graph and its nodes."""

import operator
from typing import Annotated, Any, TypedDict


class DigestState(TypedDict):
    items: list[dict[str, Any]]
    cleaned_items: Annotated[list[dict[str, Any]], operator.add]
    final_digest: str


class ItemState(TypedDict):
    item: dict[str, Any]
