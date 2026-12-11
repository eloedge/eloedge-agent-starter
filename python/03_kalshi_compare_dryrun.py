"""Read-only dry-run pairing EloEdge model_p with Kalshi's public market API.

EloEdge intentionally carries no Kalshi order-book prices and places no trades.
This script reads EloEdge's independent probability and Kalshi's public bid/ask
separately and logs the comparison without placing any orders.
"""

import os
import sys
import requests

API_KEY = os.environ.get("ELOEDGE_API_KEY")
if not API_KEY:
    sys.exit("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)")

ELOEDGE_URL = os.environ.get("ELOEDGE_BASE_URL", "https://eloedge.com").rstrip("/")
KALSHI_URL = "https://api.elections.kalshi.com/trade-api/v2"


def main() -> None:
    r = requests.get(
        f"{ELOEDGE_URL}/api/v1/windows",
        params={"asset": "BTC"},
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=15,
    )
    r.raise_for_status()
    windows = r.json().get("windows", [])

    for w in windows:
        model_p = w.get("model_p")
        age_sec = w.get("age_sec")
        if model_p is None or (age_sec is not None and age_sec > 10):
            continue
        ticker = w.get("market", {}).get("ticker")
        if not ticker:
            continue

        kr = requests.get(f"{KALSHI_URL}/markets/{ticker}", timeout=15)
        if kr.status_code != 200:
            print(f"{ticker}: Kalshi public lookup returned HTTP {kr.status_code}")
            continue
        km = kr.json().get("market", {})
        yes_ask = km.get("yes_ask")
        yes_bid = km.get("yes_bid")
        ask_prob = (yes_ask / 100.0) if isinstance(yes_ask, (int, float)) else None
        edge_pp = ((model_p - ask_prob) * 100.0) if ask_prob is not None else None
        print(
            f"{ticker} | EloEdge model_p={model_p:.4f} (age={age_sec}s) | "
            f"Kalshi bid/ask={yes_bid}c/{yes_ask}c | "
            f"raw_diff_vs_ask={f'{edge_pp:+.2f}pp' if edge_pp is not None else 'n/a'} (dry-run only)"
        )


if __name__ == "__main__":
    main()
