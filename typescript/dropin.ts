// One query through the Tavily, Exa and Firecrawl drop-in routes. Node 18+ (global fetch).
//   SPECSTREAM_API_KEY=... npx tsx dropin.ts "your query"

const KEY = process.env.SPECSTREAM_API_KEY ?? "";
const BASE = "https://api.specstream.ai";

type Hit = { title: string; url: string };

async function post(url: string, headers: Record<string, string>, body: unknown): Promise<any> {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...headers },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(`${url}: ${response.status} ${await response.text()}`);
  return response.json();
}

// Tavily shape: results[].title, url, content
export async function tavily(query: string): Promise<Hit[]> {
  const r = await post(`${BASE}/compat/tavily/search`, { Authorization: `Bearer ${KEY}` }, { query, max_results: 10 });
  return r.results.map((x: any) => ({ title: x.title, url: x.url }));
}

// Exa shape: results[].id, url, title, publishedDate, text
export async function exa(query: string): Promise<Hit[]> {
  const r = await post(`${BASE}/compat/exa/search`, { "x-api-key": KEY }, { query, numResults: 10 });
  return r.results.map((x: any) => ({ title: x.title, url: x.url }));
}

// Firecrawl v2 shape: data.web[].url, title, description
export async function firecrawl(query: string): Promise<Hit[]> {
  const r = await post(`${BASE}/firecrawl/v2/search`, { Authorization: `Bearer ${KEY}` }, { query, limit: 10 });
  return r.data.web.map((x: any) => ({ title: x.title, url: x.url }));
}

const query = process.argv.slice(2).join(" ") || "who makes the fastest vector database";
(async () => {
  for (const [name, run] of Object.entries({ tavily, exa, firecrawl })) {
    const start = performance.now();
    const hits = await run(query);
    console.log(`\n== ${name} shape, ${Math.round(performance.now() - start)} ms`);
    hits.slice(0, 3).forEach((h) => console.log(`   ${h.title}\n   ${h.url}`));
  }
})();
