// Cloudflare Pages Function: POST /api/tool-use counts one use of a free tool (19 Dec 2026).
// The quote follow-up writer sends {"tool":"quote-follow-up"} once per page load, when the
// "Write my messages" button is first pressed. Nothing the visitor typed is sent or stored.
//
// Stored in the same KV namespace as /go/ clicks (bound as CLICKS), so the Monday check reads it
// alongside them. Key: date|tool-<name>|use|-   e.g. 2026-12-21|tool-quote-follow-up|use|-
// Bots and scripts are stored under channel "bot" instead of "use" (same rules as /go/).
// Without the CLICKS binding the call simply returns 204.

const TOOLS = new Set(["quote-follow-up"]);
const BOTS = /bot\b|bot\/|crawl|spider|slurp|preview|headless|playwright|puppeteer|selenium|curl|wget|python|node-fetch|undici|axios|go-http-client|okhttp|java\//i;

export async function onRequestPost({ request, env, waitUntil }) {
  let tool = "";
  try {
    const data = await request.json();
    tool = String(data.tool || "").toLowerCase();
  } catch {
    return done();
  }
  if (!TOOLS.has(tool) || !env.CLICKS) return done();

  const ua = request.headers.get("User-Agent") || "";
  const ref = request.headers.get("Referer") || request.headers.get("Origin") || "";
  const human = ua && !BOTS.test(ua) && request.headers.get("Accept-Language") && /understandaiwithme\.com|\.pages\.dev/.test(ref);
  const key = `${new Date().toISOString().slice(0, 10)}|tool-${tool}|${human ? "use" : "bot"}|-`;
  waitUntil(
    (async () => {
      const n = parseInt((await env.CLICKS.get(key)) || "0", 10) || 0;
      await env.CLICKS.put(key, String(n + 1));
    })().catch(() => {})
  );
  return done();
}

export function onRequestGet() {
  return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
}

function done() {
  return new Response(null, { status: 204, headers: { "Cache-Control": "no-store" } });
}
