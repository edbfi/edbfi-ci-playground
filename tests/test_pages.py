# SPDX-License-Identifier: AGPL-3.0-only
from playground_probe.pages import paginate


def test_paginate() -> None:
    assert paginate(["a", "b", "c", "d"], 2) == [["a", "b"], ["c", "d"]]


def test_paginate_keeps_partial_page() -> None:
    assert paginate(["a", "b", "c"], 2) == [["a", "b"], ["c"]]
