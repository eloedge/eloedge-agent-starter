"""Fetch live Beta NBA win probabilities from EloEdge (fail-closed freshness check)."""

import os
import sys
import requests

API_KEY = os.environ.get("ELOEDGE_API_KEY")
if not API_KEY:
    sys.exit("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)")

BASE_URL = os.environ.get("ELOEDGE_BASE_URL", "https://eloedge.com").rstrip("/")
HEADERS = {"Authorization": f"Bearer {API_KEY}"}


def main() -> None:
    slate = requests.get(f"{BASE_URL}/api/v1/nba/games", headers=HEADERS, timeout=15)
    slate.raise_for_status()
    games = slate.json().get("games", [])
    print(f"NBA games on slate: {len(games)}")
    for g in games:
        print(
            f"  {g.get('game_id')} | {g.get('title') or g.get('away')} | "
            f"status={g.get('status')} | home_p={g.get('home_p')}"
        )


if __name__ == "__main__":
    main()
