# EloEdge Agent, Backtesting & API Starter (`eloedge.com`)

Working Python, TypeScript, and MCP starter templates for **[EloEdge](https://eloedge.com)** (operated by **EloEdge LLC**)—built around the historical data and live probability feeds quantitative traders and AI agents need to **create, backtest, and run their own prediction-market trading algorithms**:

- **Historical SQL & Apache Parquet Data Store (6.7B+ rows):** settled Kalshi & Polymarket markets, 1-second spot price history, recorded model probabilities & track records (`model-track-record`, `model-p-1s`), 15-minute crypto tick & window archives, Polymarket Outliers history, and macro catalyst schedules. Live intraday datasets publish every 5–15 minutes as windows settle; browse the catalog free at [eloedge.com/data](https://eloedge.com/data) and query via read-only SQL or bulk Apache Parquet downloads.
- **Calibrated live probability models (`model_p`):** independent real-time probability feeds for Kalshi financial markets (15-minute crypto & gold/silver, hourly & daily price ladders, S&P 500 & Nasdaq-100 daily up/down, commodity dailies), Polymarket US 5-minute & hourly crypto windows, and **7 Beta live sports feeds** (NBA, CBB, NFL, NHL, NCAAF, Tennis, Soccer).
- **EloEdge Outliers (Polymarket):** baseline-relative unusual-trading surveillance checked every 30 seconds (fresh-wallet big first bets, new-wallet waves, money rushes, price jumps, long-shot loading, proven wallets, dormant wallets) with an empirical scorecard (Plus, Pro, and Ultra; methodology public at [eloedge.com/predictions/methods](https://eloedge.com/predictions/methods)) and immutable revision cursor.
- **Read-only by design:** EloEdge carries **no Kalshi order-book prices** and **places no trades**. Pair EloEdge's historical datasets and independent probability/anomaly layer with Kalshi's or Polymarket's native API for quotes and execution.

> **Disambiguation:** This repository is for **EloEdge LLC (`https://eloedge.com`)** and is not affiliated with `eloedge.org`, `JerkyJesse/ELOEdge`, Elo Touch Solutions (`Elo Edge Connect`), or the sports-betting app `Outlier.bet` (EloEdge Outliers is a Polymarket unusual-trading detector).

---

## 1. Fastest MCP Setup (Claude Code, Cursor, Codex)

EloEdge hosts two Streamable HTTP MCP servers (no local packages required):

| Server | Streamable HTTP URL | Tools |
|---|---|---|
| **Historical SQL & Parquet Data MCP** | `https://eloedge.com/api/mcp-data/mcp` | 4 tools (`data_catalog`, `data_describe`, `data_query`, `data_files`) — backtesting & strategy research over 6.7B+ rows |
| **Live Probabilities, Outliers & Sports MCP** | `https://eloedge.com/api/mcp/mcp` | 49 tools (45 named + 4 legacy aliases) — live `model_p`, Outliers & catalysts |

### Option A — Interactive Agent Self-Connect (Signed-In Account)
Paste this prompt into Claude Code, Cursor, or any MCP-capable agent:
```text
Connect me to EloEdge using https://eloedge.com/auth.md
```
Your agent will display a short link and 6-digit approval code to connect via Google or X for up to 30 days (read-only).

### Option B — Static API Key (`ek_...`, Best for Config Files & Bots)
Create a key on [eloedge.com/account](https://eloedge.com/account) (Plus is $30/mo or $300/yr with a 7-day free trial, card required; Pro is $50/mo and Ultra is $75/mo. Free signed-in web accounts browse live probabilities and the `/data` catalog in the browser).

**Claude Code CLI** (see [`configs/claude-code.sh`](configs/claude-code.sh)):
```bash
claude mcp add --transport http eloedge https://eloedge.com/api/mcp/mcp \
  --header "Authorization: Bearer ek_your_key"

claude mcp add --transport http eloedge-data https://eloedge.com/api/mcp-data/mcp \
  --header "Authorization: Bearer ek_your_key"
```

**Cursor** — copy [`configs/cursor-mcp.json`](configs/cursor-mcp.json) to `.cursor/mcp.json`.  
**Codex** — copy [`configs/codex-config.toml`](configs/codex-config.toml) into `~/.codex/config.toml` and `export ELOEDGE_API_KEY=ek_your_key`.

---

## 2. Working Code Examples

Install Python dependencies once:
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r python/requirements.txt
export ELOEDGE_API_KEY="ek_your_key"
```

| File | What It Demonstrates |
|---|---|
| [`python/01_crypto15m_rest.py`](python/01_crypto15m_rest.py) | Fetch open Kalshi 15-minute crypto windows (`KXBTC15M`, ETH, SOL, XRP, etc.) with `model_p`, strike, `settle_avg_so_far`, and `age_sec` |
| [`python/02_crypto15m_sse_stream.py`](python/02_crypto15m_sse_stream.py) | Minimal Server-Sent Events live push listener (`/api/v1/stream`, 1 unit per connected minute) |
| [`python/03_kalshi_compare_dryrun.py`](python/03_kalshi_compare_dryrun.py) | Read-only example pairing EloEdge `model_p` with Kalshi's free public order-book endpoint (logs edge only; places no orders) |
| [`python/04_polymarket_outliers_poller.py`](python/04_polymarket_outliers_poller.py) | Poll Polymarket unusual-trading Outliers & immutable revision cursor (`/api/v1/outliers/revisions`) |
| [`python/05_sql_calibration_backtest.py`](python/05_sql_calibration_backtest.py) | Run read-only SQL over `"model-track-record"` via `POST /api/v1/data/query` to inspect Brier score and calibration |
| [`python/06_sports_live_nba.py`](python/06_sports_live_nba.py) | Fetch live Beta NBA win probabilities and respect fail-closed freshness / `withheld` fields |
| [`typescript/stream-windows.ts`](typescript/stream-windows.ts) | Minimal TypeScript SSE stream client (Node 22+ built-in `fetch`) |
| [`prompts/kalshi-research-agent.md`](prompts/kalshi-research-agent.md) | Copy-paste system prompt for a read-only Kalshi & Polymarket research agent |

---

## 3. Machine-Readable Docs & Links

- **Compact agent quickstart (~6 KB):** https://eloedge.com/mcp-quickstart.md
- **OpenAPI 3.1.0 spec:** https://eloedge.com/openapi.json
- **LLM overview (`llms.txt`):** https://eloedge.com/llms.txt
- **Full MCP reference & changelog:** https://eloedge.com/mcp.md · https://eloedge.com/mcp-changelog.md
- **Data MCP & SQL reference:** https://eloedge.com/data.md · https://eloedge.com/data
- **Pricing & plan limits:** https://eloedge.com/pricing
- **Guides & comparisons:** https://eloedge.com/guides · https://eloedge.com/compare

### Glama MCP Connector Listings
Browse EloEdge's MCP tool definitions, inspect quality scores, or test the hosted endpoints online with [MCP Inspector](https://glama.ai/mcp/inspector):

- [EloEdge Live Probabilities & Outliers MCP on Glama](https://glama.ai/mcp/connectors/com.eloedge/kalshi-prediction-markets)  
  [![EloEdge MCP connector](https://glama.ai/mcp/connectors/com.eloedge/kalshi-prediction-markets/badges/score.svg)](https://glama.ai/mcp/connectors/com.eloedge/kalshi-prediction-markets)
- [EloEdge Historical SQL & Parquet Data MCP on Glama](https://glama.ai/mcp/connectors/com.eloedge/prediction-market-data)  
  [![EloEdge Data MCP connector](https://glama.ai/mcp/connectors/com.eloedge/prediction-market-data/badges/score.svg)](https://glama.ai/mcp/connectors/com.eloedge/prediction-market-data)

---

*Probabilities (`model_p`) are a statistical model's output, not financial advice or a guarantee of any outcome. Nothing in this repository places trades.*
