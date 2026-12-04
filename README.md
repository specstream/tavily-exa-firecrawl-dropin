# Drop-in search for Tavily, Exa, Firecrawl, SerpApi and Brave

[SpecStream](https://specstream.ai/?src=gh-dropin) answers the search requests of Tavily, Exa, Firecrawl, SerpApi, Brave, Serper, Perplexity and Bing in each one's own JSON. Keep your client, change its base URL, use a SpecStream key. Every drop-in route runs the fast tier: $1 per 1,000 searches at a 937 ms median.

| You use | Set the base URL to | Request | Key goes in |
|---|---|---|---|
| Tavily | `https://api.specstream.ai/compat/tavily` | `POST /search` | Bearer token or `api_key` |
| Exa | `https://api.specstream.ai/compat/exa` | `POST /search`, `POST /contents` | `x-api-key` or Bearer |
| Firecrawl v2 | `https://api.specstream.ai/firecrawl` | `POST /v2/search`, `POST /v2/scrape` | Bearer token |
| SerpApi | `https://api.specstream.ai/serpapi` | `GET /search.json?engine=google` | `api_key` |
| Brave Search API | `https://api.specstream.ai` | `GET /res/v1/web/search` | `X-Subscription-Token` |
| Serper | `https://api.specstream.ai/serper` | `POST /search` | `X-API-KEY` |
| Perplexity Search | `https://api.specstream.ai/perplexity` | `POST /search` | Bearer token |
| Bing Web Search v7 | `https://api.specstream.ai` | `GET /v7.0/search` | `Ocp-Apim-Subscription-Key` |

## In the official SDKs

```python
from tavily import TavilyClient
tavily = TavilyClient(api_key=SPECSTREAM_API_KEY, api_base_url="https://api.specstream.ai/compat/tavily")

from exa_py import Exa
exa = Exa(api_key=SPECSTREAM_API_KEY, base_url="https://api.specstream.ai/compat/exa")

import serpapi
client = serpapi.Client(api_key=SPECSTREAM_API_KEY)
client.BASE_DOMAIN = "https://api.specstream.ai/serpapi"
```

## Run the examples

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). New accounts get $2 of free credit, which is 2,000 fast searches, with no card.

```bash
export SPECSTREAM_API_KEY=your_key

# Python 3.9+, standard library only: one query through every drop-in route
python python/dropin.py "who makes the fastest vector database"

# Time each route: 10 calls each, median and p90 in ms
python python/compare_latency.py "who makes the fastest vector database" --calls 10

# Node 18+
npx tsx typescript/dropin.ts "who makes the fastest vector database"
```

`compare_latency.py` also times the original providers when their own keys are set (`TAVILY_API_KEY`, `EXA_API_KEY`, `FIRECRAWL_API_KEY`, `SERPAPI_API_KEY`, `BRAVE_API_KEY`), so you measure both sides from your own machine.

## Guides and comparisons

* Migration guides: [Tavily](https://specstream.ai/migrate/tavily), [Exa](https://specstream.ai/migrate/exa), [Firecrawl](https://specstream.ai/migrate/firecrawl), [SerpApi](https://specstream.ai/migrate/serpapi), [Brave](https://specstream.ai/migrate/brave), [all of them](https://specstream.ai/migrate)
* Side by side: [vs Tavily](https://specstream.ai/vs/tavily), [vs Exa](https://specstream.ai/vs/exa), [vs Firecrawl](https://specstream.ai/vs/firecrawl), [vs SerpApi](https://specstream.ai/vs/serpapi), [vs Brave](https://specstream.ai/vs/brave-search-api)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Scores and method on public benchmarks: [specstream.ai/benchmarks](https://specstream.ai/benchmarks)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
