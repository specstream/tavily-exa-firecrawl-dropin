"""Time the same query on each drop-in route, and on the original provider when its key is set.

    SPECSTREAM_API_KEY=... python compare_latency.py "your query" --calls 10
"""

import argparse
import json
import os
import statistics
import time
import urllib.request

from routes import BASES, request, results

OWN_KEYS = {"tavily": "TAVILY_API_KEY", "exa": "EXA_API_KEY", "firecrawl": "FIRECRAWL_API_KEY",
            "serpapi": "SERPAPI_API_KEY", "brave": "BRAVE_API_KEY"}


def timed(provider: str, base: str, key: str, query: str) -> tuple[float, int]:
    method, url, headers, body = request(provider, base, key, query)
    start = time.perf_counter()
    with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=headers, method=method), timeout=60) as r:
        answer = json.load(r)
    return (time.perf_counter() - start) * 1000, len(results(provider, answer))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("query", nargs="?", default="who makes the fastest vector database")
    parser.add_argument("--calls", type=int, default=10)
    args = parser.parse_args()
    print(f"{'route':34s} {'median ms':>10s} {'p90 ms':>8s} {'results':>8s}")
    for provider, (ours, theirs) in BASES.items():
        sides = [("SpecStream, " + provider + " shape", ours, os.environ["SPECSTREAM_API_KEY"])]
        if os.environ.get(OWN_KEYS[provider]):
            sides.append((provider + " itself", theirs, os.environ[OWN_KEYS[provider]]))
        for label, base, key in sides:
            runs = [timed(provider, base, key, f"{args.query} {i}" if i else args.query) for i in range(args.calls)]
            ms = sorted(r[0] for r in runs)
            p90 = ms[min(len(ms) - 1, int(len(ms) * 0.9))]
            print(f"{label:34s} {statistics.median(ms):10.0f} {p90:8.0f} {statistics.median(r[1] for r in runs):8.0f}")


if __name__ == "__main__":
    main()
