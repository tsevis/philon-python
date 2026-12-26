"""Finding things inside a conversion result, without a window.

Pages are counted by position. A conversion of pages 5-8 has four pages and
four previews, and none of them sits at its own page number.
"""

from __future__ import annotations

from typing import Any


def page_position(document: dict[str, Any] | None, page_id: str | None) -> int:
    """Where a page sits among the converted ones; the first when unknown."""
    pages = (document or {}).get("pages") or []
    return next((index for index, page in enumerate(pages) if str(page.get("id")) == str(page_id)), 0)


def page_id_at(document: dict[str, Any] | None, position: int) -> str | None:
    pages = (document or {}).get("pages") or []
    return str(pages[position].get("id")) if 0 <= position < len(pages) else None


def first_block_id(document: dict[str, Any] | None, page_id: str) -> str | None:
    """The block to select for a page, or None for a page with no blocks."""
    blocks = (document or {}).get("blocks") or []
    return next((str(block.get("id")) for block in blocks if str(block.get("page")) == page_id), None)


def with_replaced_block(result: dict[str, Any], ir_path: str, replacement: dict[str, Any]) -> dict[str, Any]:
    """A copy of the result with one block of one document replaced.

    The document is named by its IR path. Block ids repeat between documents,
    and another one may have been opened while a repair was running.
    """
    block_id = str(replacement.get("id"))

    def updated(document: dict[str, Any]) -> dict[str, Any]:
        if document.get("outputs", {}).get("ir") != ir_path:
            return document
        return {**document, "blocks": [replacement if str(block.get("id")) == block_id else block
                                       for block in document.get("blocks", [])]}

    return {**result, "results": [updated(document) for document in result.get("results", [])]}
