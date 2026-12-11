"""Minimal Server-Sent Events (SSE) live push client for EloEdge 15-minute windows.

Costs 1 usage unit per connected minute regardless of how many ticks arrive.
Use tool=crypto15m_windows or tool=commodity15m_windows.
"""

import json
import os
import sys
import urllib.request

API_KEY = os.environ.get("ELOEDGE_API_KEY")
if not API_KEY:
    sys.exit("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)")

BASE_URL = os.environ.get("ELOEDGE_BASE_URL", "https://eloedge.com").rstrip("/")
TOOL = os.environ.get("ELOEDGE_STREAM_TOOL", "crypto15m_windows")
ASSET = os.environ.get("ELOEDGE_STREAM_ASSET", "BTC")


def main() -> None:
    url = f"{BASE_URL}/api/v1/stream?tool={TOOL}&asset={ASSET}"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Accept": "text/event-stream",
        },
    )
    print(f"Connecting to {url} ...")
    with urllib.request.urlopen(req, timeout=60) as resp:
        for raw in resp:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data: "):
                continue
            msg = json.loads(line[6:])
            rows = msg.get("windows") or msg.get("upsert") or []
            for row in rows:
                mkt = row.get("market", {})
                print(
                    f"{mkt.get('ticker', '?')} "
                    f"model_p={row.get('model_p')} "
                    f"spot={row.get('spot')} "
                    f"secs_to_close={row.get('secs_to_close')} "
                    f"age_sec={row.get('age_sec')}"
                )


if __name__ == "__main__":
    main()
