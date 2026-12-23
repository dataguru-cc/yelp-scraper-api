"""Yelp scraper API: DataGuru Python SDK example.

Runs DataGuru's Yelp APIs and prints the JSON they return:
  - Yelp Business Search: $0.012 per successful request ($12.00 per 1,000)
  - Yelp Reviews & Owner Replies: $0.005 per successful request ($5.00 per 1,000)
  - Yelp Business & Restaurant Details: $0.0015 per successful request ($1.50 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py yelp-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def yelp_search(dg):
    """Yelp Business Search: Search local businesses and restaurants on Yelp by keyword and location, extracting names, ratings, review counts, price tiers, categories, status, snippets and photos from the first page of results."""
    return dg.call(
        "yelp-search",
        query="pizza",
        location="New York, NY",
    )


def yelp_reviews(dg):
    """Yelp Reviews & Owner Replies: Extract Yelp user reviews, ratings, dates, reviewer stats, review highlights, and business owner replies."""
    return dg.call(
        "yelp-reviews",
        target="sightglass-coffee-san-francisco-7",
    )


def yelp_details(dg):
    """Yelp Business & Restaurant Details. Finds a URL with Yelp Business Search first (both calls are billed)."""
    results = yelp_search(dg)
    url = first_url(results, r"https://www\.yelp\.com/biz/[\w%-]+")
    return dg.call("yelp-details", target=url)


EXAMPLES = {
    "yelp-search": yelp_search,
    "yelp-reviews": yelp_reviews,
    "yelp-details": yelp_details,
}
DEFAULT = ['yelp-search', 'yelp-reviews', 'yelp-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
