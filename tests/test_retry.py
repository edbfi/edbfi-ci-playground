# SPDX-License-Identifier: AGPL-3.0-only
from playground_probe.retry import backoff_delay


def test_backoff_delay() -> None:
    assert [backoff_delay(n) for n in range(3)] == [0.5, 1.0, 2.0]
    assert backoff_delay(20) == 30.0
    assert backoff_delay(5000) == 30.0
