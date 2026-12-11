"""Poll EloEdge Outliers (Polymarket unusual trading) with an immutable revision cursor."""

import os
import sys
import requests

API_KEY = os.environ.get("ELOEDGE_API_KEY")
if not API_KEY:
    sys.exit("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)")

BASE_URL = os.environ.get("ELOEDGE_BASE_URL", "https://eloedge.com").rstrip("/")
HEADERS = {"Authorization": f"Bearer {API_KEY}"}


def main() -> None:
    r = requests.get(f"{BASE_URL}/api/v1/outliers", params={"limit": 10}, headers=HEADERS, timeout=15)
    r.raise_for_status()
    data = r.json()
    items = data.get("outliers") or data.get("items") or []
    print(f"Latest Polymarket Outliers ({len(items)} shown):")
    for item in items:
        kind = item.get("kind", "?")
        strength = item.get("strength", "?")
        story = item.get("story") or item.get("summary") or item.get("market_question") or ""
        print(f"  [{kind}] strength={strength} :: {story}")

    rev = requests.get(f"{BASE_URL}/api/v1/outliers/revisions", params={"limit": 5}, headers=HEADERS, timeout=15)
    rev.raise_for_status()
    revs = rev.json()
    print("\nRevision cursor sample keys:", list(revs.keys()))


if __name__ == "__main__":
    main()
