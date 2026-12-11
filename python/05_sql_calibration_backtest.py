"""Run a read-only SQL calibration audit over EloEdge's model-track-record dataset."""

import os
import sys
import requests

API_KEY = os.environ.get("ELOEDGE_API_KEY")
if not API_KEY:
    sys.exit("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)")

BASE_URL = os.environ.get("ELOEDGE_BASE_URL", "https://eloedge.com").rstrip("/")

SQL = """
SELECT book,
       COUNT(*) AS n,
       ROUND(AVG(model_p), 4) AS avg_model_p,
       ROUND(AVG(CAST(settled_yes AS DOUBLE)), 4) AS realized_yes,
       ROUND(AVG(POWER(model_p - CAST(settled_yes AS DOUBLE), 2)), 4) AS brier
FROM "model-track-record"
WHERE model_p IS NOT NULL
  AND settled_yes IS NOT NULL
  AND reading_at <= mark_time
GROUP BY book
ORDER BY n DESC
LIMIT 15
""".strip()


def main() -> None:
    resp = requests.post(
        f"{BASE_URL}/api/v1/data/query",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={"sql": SQL},
        timeout=45,
    )
    resp.raise_for_status()
    out = resp.json()
    cols = [c["name"] if isinstance(c, dict) else str(c) for c in out.get("columns", [])]
    print(" | ".join(cols))
    print("-" * 72)
    for row in out.get("rows", []):
        print(" | ".join(str(x) for x in row))


if __name__ == "__main__":
    main()
