# SPDX-License-Identifier: AGPL-3.0-only
"""Split probe results into pages."""


def paginate(items: list[str], per_page: int) -> list[list[str]]:
    """Return every item, in order, in pages of at most `per_page` items."""
    if per_page < 1:
        raise ValueError("per_page must be at least 1")
    page_count = len(items) // per_page
    return [items[page * per_page : (page + 1) * per_page] for page in range(page_count)]
