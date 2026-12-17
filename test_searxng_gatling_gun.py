#!/usr/bin/env python3
import json
import subprocess
import time
import urllib.parse
import urllib.request

ROTATOR_URL = "http://localhost:8081/search"
CONTAINER_NAME = "searxng-gatling-bin"
MAX_HITS_DISPLAYED = 10  # Set to None to print all 20 results per engine

EXPECTED_ENGINES = [
    "google cse",
    "brave",
    "duckduckgo",
    "bing",
    "yahoo",
]

TEST_QUERIES = [
    "linux kernel architecture",
    "python asyncio event loop",
    "kubernetes k3s networking",
    "docker multi stage build",
    "rust memory safety",
]


def query_rotator(query: str) -> dict:
    params = urllib.parse.urlencode({"q": query, "format": "json"})
    url = f"{ROTATOR_URL}?{params}"
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=25) as resp:
        assert resp.status == 200, f"Expected HTTP 200, got {resp.status}"
        return json.loads(resp.read().decode("utf-8"))


def main():
    print(f"Testing gatling gun at {ROTATOR_URL} with {len(TEST_QUERIES)} queries...\n")
    engines_used = []
    failures = []

    for idx, query in enumerate(TEST_QUERIES, start=1):
        start = time.perf_counter()
        try:
            data = query_rotator(query)
            elapsed = time.perf_counter() - start
            results = data.get("results", [])

            returned_engines = sorted(
                {eng for r in results for eng in r.get("engines", [])}
            )
            primary_engine = returned_engines[0] if returned_engines else "NONE"
            engines_used.append(primary_engine)

            status = "PASS" if len(results) > 0 else "WARN (0 results)"
            print("=" * 80)
            print(
                f"[{idx}/5] {status} | Query: '{query}'\n"
                f"      Engine(s): {returned_engines} | Total Hits: {len(results)} | Time: {elapsed:.2f}s"
            )
            print("-" * 80)

            hits_to_show = results[:MAX_HITS_DISPLAYED] if MAX_HITS_DISPLAYED else results
            for rank, item in enumerate(hits_to_show, start=1):
                title = item.get("title", "No Title").strip().replace("\n", " ")
                url = item.get("url", "No URL").strip()
                print(f"  {rank:2d}. {title}\n      {url}")

            if MAX_HITS_DISPLAYED and len(results) > MAX_HITS_DISPLAYED:
                print(f"  ... ({len(results) - MAX_HITS_DISPLAYED} more hits)")
            print()

            if len(results) == 0:
                failures.append(f"Query {idx} ('{query}') returned 0 results")

        except Exception as e:
            print(f"[{idx}/5] FAIL | Query: '{query}' -> {e}\n")
            failures.append(f"Query {idx} ('{query}') raised error: {e}")

    unique_engines = set(engines_used)
    print("=" * 80)
    print(f"Engines observed in order: {engines_used}")
    print(f"Unique engines hit:        {len(unique_engines)}/{len(EXPECTED_ENGINES)}")

    if unique_engines == set(EXPECTED_ENGINES) and not failures:
        print("RESULT: PASS — All 5 engines rotated cleanly and returned valid results.")
    else:
        missing = set(EXPECTED_ENGINES) - unique_engines
        print("RESULT: PARTIAL/FAIL")
        if missing:
            print(f"  - Engines not hit (may have returned 0 results & failed over): {sorted(missing)}")
        for f in failures:
            print(f"  - {f}")

    print("\n--- Container [rotator] Logs ---")
    try:
        logs = subprocess.check_output(
            ["sudo", "docker", "logs", "--tail", "15", CONTAINER_NAME],
            stderr=subprocess.STDOUT,
            text=True,
        )
        for line in logs.splitlines():
            if "[rotator]" in line:
                print(line)
    except Exception as e:
        print(f"(Could not fetch container logs automatically: {e})")


if __name__ == "__main__":
    main()
