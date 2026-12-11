#!/usr/bin/env bash
# Add both EloEdge Streamable HTTP MCP servers to Claude Code.
# Usage: ELOEDGE_API_KEY=ek_your_key bash configs/claude-code.sh
set -euo pipefail
: "${ELOEDGE_API_KEY:?Set ELOEDGE_API_KEY=ek_your_key first (create one at https://eloedge.com/account)}"

claude mcp add --transport http eloedge https://eloedge.com/api/mcp/mcp \
  --header "Authorization: Bearer ${ELOEDGE_API_KEY}"

claude mcp add --transport http eloedge-data https://eloedge.com/api/mcp-data/mcp \
  --header "Authorization: Bearer ${ELOEDGE_API_KEY}"

echo "Added eloedge (49 live tools) and eloedge-data (4 SQL/Parquet tools)."
