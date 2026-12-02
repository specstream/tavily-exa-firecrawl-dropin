"""One query through every drop-in route, each answered in its provider's own JSON.

    SPECSTREAM_API_KEY=... python dropin.py "your query"
"""

import json
import os
import sys
import urllib.request

from routes import BASES, request, results


def search(provider: str, query: str) -> list[tuple[str, str]]:
    method, url, headers, body = request(provider, BASES[provider][0], os.environ["SPECSTREAM_API_KEY"], query)
    with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=headers, method=method), timeout=30) as r:
        return results(provider, json.load(r))


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "who makes the fastest vector database"
    for provider in BASES:
        print(f"\n== {provider} shape, via {BASES[provider][0]}")
        for title, url in search(provider, query)[:3]:
            print(f"   {title}\n   {url}")
