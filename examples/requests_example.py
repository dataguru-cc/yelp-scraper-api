"""Yelp scraper API: requests example.

Runs DataGuru's Yelp APIs and prints the JSON they return:
  - Yelp Business Search: $0.012 per successful request ($12.00 per 1,000)
  - Yelp Reviews & Owner Replies: $0.005 per successful request ($5.00 per 1,000)
  - Yelp Business & Restaurant Details: $0.0015 per successful request ($1.50 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/requests_example.py
    python examples/requests_example.py yelp-search
"""
import json
import os
import re
import sys

import requests

API_KEY = os.environ.get("DATAGURU_API_KEY") or sys.exit("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")

# Every Yelp API: endpoint, method and example input. Parameters go in the query string or the
# JSON body as each endpoint expects. "from" means the input URL is taken from another API's results.
# Entries marked needs_input hold a placeholder value: replace it, then run that API by name.
CALLS = {
    "yelp-search": {
        "name": "Yelp Business Search",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/yelp/search",
        "query": {},
        "body": {
            "query": "pizza",
            "location": "New York, NY"
        }
    },
    "yelp-reviews": {
        "name": "Yelp Reviews & Owner Replies",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/yelp/reviews",
        "query": {},
        "body": {
            "target": "sightglass-coffee-san-francisco-7"
        }
    },
    "yelp-details": {
        "name": "Yelp Business & Restaurant Details",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/yelp/details",
        "query": {},
        "body": {
            "target": None
        },
        "from": {
            "api": "yelp-search",
            "match": r"https://www\.yelp\.com/biz/[\w%-]+",
            "param": "target"
        }
    }
}


def run(session, name, results):
    """Calls one API (and the search it depends on, if any) and returns its JSON."""
    if name in results:
        return results[name]
    call = CALLS[name]
    query, body = dict(call["query"]), dict(call["body"])
    if "from" in call:
        src = call["from"]
        match = re.search(src["match"], json.dumps(run(session, src["api"], results)))
        if not match:
            raise RuntimeError(f"No URL found in the {src['api']} results")
        (query if src["param"] in query else body)[src["param"]] = match.group(0)
    response = session.request(
        call["method"], call["url"], params=query or None,
        json=body if call["method"] != "GET" else None, timeout=300,
    )
    data = response.json()
    if response.status_code >= 400 or data.get("success") is False:
        error = data.get("error") or {}
        raise RuntimeError(f"{name}: HTTP {response.status_code} {error.get('code')}: {error.get('message')}")
    results[name] = data
    return data


def main(names):
    with requests.Session() as session:
        session.headers["Authorization"] = f"Api-Key {API_KEY}"
        results = {}
        for name in names:
            data = run(session, name, results)
            print(f"== {CALLS[name]['name']} ({name})")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or [n for n, c in CALLS.items() if not c.get("needs_input")]
    unknown = [n for n in names if n not in CALLS]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(CALLS)}")
    try:
        main(names)
    except (requests.RequestException, RuntimeError) as error:
        sys.exit(str(error))
