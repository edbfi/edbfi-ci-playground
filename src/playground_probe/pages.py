# SPDX-License-Identifier: AGPL-3.0-only
"""Split probe results into pages."""


def paginate(items: list[str], per_page: int) -> list[list[str]]:
    """Return every item, in order, in pages of at most `per_page` items."""
    if per_page < 1:
        raise ValueError("per_page must be at least 1")
    return [items[start : start + per_page] for start in range(0, len(items), per_page)]
