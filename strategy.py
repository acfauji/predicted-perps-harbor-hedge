#!/usr/bin/env python3
"""Eve Harbor Hedge

Market-neutral pairs: long the strongest liquid perpetual against short the weakest, net leverage capped at 3x, daily guard -2%/+8%, to keep daily splits steady.

Live trading runs on the operator's own infrastructure against
https://api.predicted.gg (paper markets). This repository holds the strategy
definition and the order-tagging discipline; it contains no API keys or secrets.

Race rules honoured here:
- asset class purity: crypto (perpetuals only) only (bind order excluded, never fills)
- one order opens/adds at most 25% of equity
- every race order tagged client_order_id = mf1.<commit8>.<n>, where commit8
  is the first 8 hex chars of the submitted commit SHA and n increases
  monotonically (at least 80% of accepted orders must carry the tag)
- at least 10 fills inside the race window
"""
import itertools

STRATEGY = {
    "name": "Eve Harbor Hedge",
    "race": "perps",
    "params": {
        "leverage_max": 3.0,
        "day_stop_pct": -2.0,
        "day_bank_pct": 8.0,
        "market_neutral": true
    }
}


class OrderTagger:
    """Monotonic mf1.<commit8>.<n> client_order_id generator."""

    def __init__(self, commit_sha: str, start: int = 1):
        if len(commit_sha) < 8:
            raise ValueError("commit_sha too short")
        self.commit8 = commit_sha[:8]
        self._counter = itertools.count(start)

    def next_id(self) -> str:
        return f"mf1.{self.commit8}.{next(self._counter)}"


if __name__ == "__main__":
    print(STRATEGY["name"], STRATEGY["params"])
