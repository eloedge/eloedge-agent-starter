"""Fetch open Kalshi 15-minute crypto probability windows from EloEdge."""

import os
import sys
import requests

API_KEY = os.environ.get("ELOEDGE_API_KEY")
if not API_KEY:
    sys.exit("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)")

BASE_URL = os.environ.get("ELOEDGE_BASE_URL", "https://eloedge.com").rstrip("/")


def main() -> None:
    asset = sys.argv[1].upper() if len(sys.argv) > 1 else None
    params = {"asset": asset} if asset else None
    resp = requests.get(
        f"{BASE_URL}/api/v1/windows",
        params=params,
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=15,
    )
    resp.raise_for_status()
    payload = resp.json()

    for w in payload.get("windows", []):
        mkt = w.get("market", {})
        print(
            f"{mkt.get('ticker', '?'):24s} "
            f"state={w.get('state', '?'):9s} "
            f"model_p={str(w.get('model_p')):>7s} "
            f"strike={str(mkt.get('strike')):>10s} "
            f"spot={str(w.get('spot')):>10s} "
            f"secs_left={str(w.get('secs_to_close')):>4s} "
            f"age={str(w.get('age_sec')):>4s}s"
        )


if __name__ == "__main__":
    main()
