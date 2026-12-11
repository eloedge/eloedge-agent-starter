// Minimal TypeScript SSE stream client for EloEdge (Node 22+ built-in fetch).
// Run: ELOEDGE_API_KEY=ek_your_key npx tsx typescript/stream-windows.ts

const apiKey = process.env.ELOEDGE_API_KEY;
if (!apiKey) {
  console.error("Set ELOEDGE_API_KEY=ek_your_key (create one at https://eloedge.com/account)");
  process.exit(1);
}

const baseUrl = (process.env.ELOEDGE_BASE_URL ?? "https://eloedge.com").replace(/\/+$/, "");
const tool = process.env.ELOEDGE_STREAM_TOOL ?? "crypto15m_windows";
const asset = process.env.ELOEDGE_STREAM_ASSET ?? "BTC";

async function main() {
  const url = `${baseUrl}/api/v1/stream?tool=${encodeURIComponent(tool)}&asset=${encodeURIComponent(asset)}`;
  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${apiKey}`,
      Accept: "text/event-stream",
    },
  });
  if (!res.ok || !res.body) {
    throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  }

  const decoder = new TextDecoder();
  let buf = "";
  for await (const chunk of res.body) {
    buf += decoder.decode(chunk, { stream: true });
    let idx: number;
    while ((idx = buf.indexOf("\n")) !== -1) {
      const line = buf.slice(0, idx).trim();
      buf = buf.slice(idx + 1);
      if (!line.startsWith("data: ")) continue;
      const msg = JSON.parse(line.slice(6)) as { windows?: Array<Record<string, unknown>>; upsert?: Array<Record<string, unknown>> };
      for (const row of msg.windows ?? msg.upsert ?? []) {
        const market = (row.market ?? {}) as Record<string, unknown>;
        console.log(market.ticker, "model_p=", row.model_p, "secs_to_close=", row.secs_to_close);
      }
    }
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
