"""Each provider's search request, as (name, method, url, headers, body) builders, for SpecStream or the original."""

import json
import urllib.parse

SPECSTREAM = "https://api.specstream.ai"

# provider: (SpecStream base, original base)
BASES = {
    "tavily": (f"{SPECSTREAM}/compat/tavily", "https://api.tavily.com"),
    "exa": (f"{SPECSTREAM}/compat/exa", "https://api.exa.ai"),
    "firecrawl": (f"{SPECSTREAM}/firecrawl", "https://api.firecrawl.dev"),
    "serpapi": (f"{SPECSTREAM}/serpapi", "https://serpapi.com"),
    "brave": (SPECSTREAM, "https://api.search.brave.com"),
}


def request(provider: str, base: str, key: str, query: str):
    """(method, url, headers, body bytes or None) of one search of 10 results."""
    if provider == "tavily":
        return "POST", f"{base}/search", {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, \
            json.dumps({"query": query, "max_results": 10}).encode()
    if provider == "exa":
        return "POST", f"{base}/search", {"x-api-key": key, "Content-Type": "application/json"}, \
            json.dumps({"query": query, "numResults": 10}).encode()
    if provider == "firecrawl":
        return "POST", f"{base}/v2/search", {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, \
            json.dumps({"query": query, "limit": 10}).encode()
    if provider == "serpapi":
        params = urllib.parse.urlencode({"engine": "google", "q": query, "num": 10, "api_key": key})
        return "GET", f"{base}/search.json?{params}", {}, None
    if provider == "brave":
        params = urllib.parse.urlencode({"q": query, "count": 10})
        return "GET", f"{base}/res/v1/web/search?{params}", {"X-Subscription-Token": key, "Accept": "application/json"}, None
    raise ValueError(provider)


def results(provider: str, answer: dict) -> list[tuple[str, str]]:
    """(title, url) of each result, read from the provider's own response shape."""
    if provider in ("tavily", "exa"):
        rows = answer.get("results", [])
        return [(r.get("title") or "", r.get("url") or "") for r in rows]
    if provider == "firecrawl":
        rows = (answer.get("data") or {}).get("web", [])
        return [(r.get("title") or "", r.get("url") or "") for r in rows]
    if provider == "serpapi":
        return [(r.get("title") or "", r.get("link") or "") for r in answer.get("organic_results", [])]
    if provider == "brave":
        return [(r.get("title") or "", r.get("url") or "") for r in (answer.get("web") or {}).get("results", [])]
    raise ValueError(provider)
