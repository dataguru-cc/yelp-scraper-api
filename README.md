# Yelp Scraper API

Scrape Yelp with a JSON API. This repo has working Python examples for DataGuru's Yelp scraper APIs: Yelp Business Search, Yelp Reviews & Owner Replies and Yelp Business & Restaurant Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0018 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Yelp APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Yelp Business Search](#yelp-business-search) | Search local businesses and restaurants on Yelp by keyword and location, extracting names, ratings, review counts, price tiers, categories, status, snippets and photos from the first page of results. | $0.0018 | [https://dataguru.cc/apis/yelp-search/](https://dataguru.cc/apis/yelp-search/) |
| [Yelp Reviews & Owner Replies](#yelp-reviews-owner-replies) | Extract Yelp user reviews, ratings, dates, reviewer stats, review highlights, and business owner replies. | $0.0038 | [https://dataguru.cc/apis/yelp-reviews/](https://dataguru.cc/apis/yelp-reviews/) |
| [Yelp Business & Restaurant Details](#yelp-business-restaurant-details) | Extract full Yelp business details including address, coordinates, phone, website, menu link, hours, categories, price range, amenities, and photos. | $0.002 | [https://dataguru.cc/apis/yelp-details/](https://dataguru.cc/apis/yelp-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/yelp-scraper-api.git
cd yelp-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py yelp-search
```

## Examples

Every example covers all 3 Yelp APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O yelp.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Yelp Business Search

Search local businesses and restaurants on Yelp by keyword and location, extracting names, ratings, review counts, price tiers, categories, status, snippets and photos from the first page of results.

- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/yelp-search/
- Documentation: https://dataguru.cc/documentation/yelp-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `location` | string | no | City, neighborhood, or ZIP code (e.g. San Francisco, CA) |
| `query` | string | yes | Search term (e.g. coffee, pizza) or full Yelp search URL |

**Response fields:** `search_query`, `location`, `start`, `heading`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yelp/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "location": "New York, NY"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_query": "pizza",
  "location": "New York, NY",
  "start": 0,
  "heading": "Top 10 Best pizza Near New York, New York (Updated 2026)",
  "total_results": 14,
  "results": [
    {
      "position": 3,
      "business_name": "Nolita Pizza",
      "business_slug": "nolita-pizza-new-york-2",
      "url": "https://www.yelp.com/biz/nolita-pizza-new-york-2",
      "is_sponsored": true,
      "rating": 4.5,
      "review_count": 436,
      "price_range": "$",
      "neighborhood": "Nolita",
      "categories": [
        "Pizza",
        "Gluten-Free",
        "Italian"
      ],
      "status": "Closed until 11:00 AM",
      "snippet": "\"Regina Napoletana - Amazingly good! One of the best slices I've ever had\"",
      "photo_url": "https://s3-media0.fl.yelpcdn.com/bphoto/mXTmQPNzaHxt-qY2NxwN4A/ls.jpg"
    },
    {
      "position": 9,
      "business_name": "Rubirosa",
      "business_slug": "rubirosa-new-york-2",
      "url": "https://www.yelp.com/biz/rubirosa-new-york-2",
      "is_sponsored": false,
      "rating": 4.3,
      "review_count": 38,
      "price_range": "$$",
      "neighborhood": "Nolita",
      "categories": [
        "Italian",
        "Pizza"
      ],
      "status": "Closed until 11:00 AM",
      "snippet": "\"Extremely delicious pizza . The pasta was also amazing. Easily the best pizza I've ever had.\"",
      "photo_url": "https://s3-media0.fl.yelpcdn.com/bphoto/l0Phrnhhj78RFiDhLIOUyQ/ls.jpg"
    },
    {
      "position": 14,
      "business_name": "2 Doors Cafe & Pizzeria",
      "business_slug": "2-doors-cafe-and-pizzeria-new-york-3",
      "url": "https://www.yelp.com/biz/2-doors-cafe-and-pizzeria-new-york-3",
      "is_sponsored": true,
      "rating": 4.9,
      "review_count": 11,
      "price_range": "",
      "neighborhood": "Murray Hill",
      "categories": [
        "Pizza",
        "Cafes",
        "Breakfast & Brunch"
      ],
      "status": "Open until 11:00 PM",
      "snippet": "2 Doors Cafe & Pizzeria, One neighborhood, Endless Flavor. Your New Neighborhood Favorite Is Here! | 2 Doors Cafe & Pizzeria From your morning coffee…",
      "photo_url": "https://s3-media0.fl.yelpcdn.com/bphoto/oHCzRJ2ODiUO9LmHfNzXRw/ls.jpg"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yelp Business Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Yelp Reviews & Owner Replies

Extract Yelp user reviews, ratings, dates, reviewer stats, review highlights, and business owner replies.

- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/reviews`
- Price: $0.0038 per successful request ($3.80 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/yelp-reviews/
- Documentation: https://dataguru.cc/documentation/yelp-reviews/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `sort_by` | string | no | Sort order, relevance_desc (default), date_desc, date_asc, rating_desc, rating_asc or elites_desc |
| `start` | integer | no | Offset of the first review, in steps of 10 (0, 10, 20, ...) Default: `0`. |
| `target` | string | yes | Yelp business slug or business URL (e.g. sightglass-coffee-san-francisco-7). A not_recommended_reviews URL returns Yelp's filtered reviews instead |

**Response fields:** `business_name`, `business_slug`, `url`, `start`, `total_reviews_scraped`, `reviews`, `review_highlights`, `review_type`, `sort_by`, `total_reviews`, `has_more`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yelp/reviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "sightglass-coffee-san-francisco-7"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "business_name": "Sightglass Coffee",
  "business_slug": "sightglass-coffee-san-francisco-7",
  "url": "https://www.yelp.com/biz/sightglass-coffee-san-francisco-7",
  "review_type": "recommended",
  "sort_by": "relevance_desc",
  "start": 0,
  "total_reviews": 2239,
  "has_more": true,
  "total_reviews_scraped": 10,
  "reviews": [
    {
      "review_id": "cM3ax1HqQ6Ph_ekXQkrSww",
      "reviewer_name": "Siri B.",
      "reviewer_location": "Santa Clara, CA",
      "reviewer_stats": {
        "friends": 65,
        "reviews": 44,
        "photos": 144
      },
      "rating": 5.0,
      "date": "2026-11-30",
      "text": "I've finally visited Sightglass and as it shows in the great rating this place has, it matches with my experience seamlessly! I loved the rustic, raw, retro ambiance this branch of Sightglass has. The place is vast and somehow even the clutter/inventory blends in so well in the ambiance...\nThere's plenty of seating upstairs and some seating downstairs too. This coffee shop is perfect for working…",
      "photos": [
        "https://s3-media0.fl.yelpcdn.com/bphoto/Ml_Zf5TS3GAWI2Pr2WR3HA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/koDbYnT10vOG02WwV4D1rQ/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/5B8NEjuSqAyxJiUt9Y8dTQ/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/vzBFdQHT2EJF2FuiB4tIdg/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/FuNlDJlpS48d0xQuNSVAKQ/o.jpg"
      ],
      "owner_reply": null
    },
    {
      "review_id": "eKWWQ8_ONRIZ9n1HEMbAeg",
      "reviewer_name": "Michelle F.",
      "reviewer_location": "San Rafael, CA",
      "reviewer_stats": {
        "friends": 150,
        "reviews": 1861,
        "photos": 4862
      },
      "rating": 5.0,
      "date": "2026-12-14",
      "text": "The ambiance reminds me of an old warehouse. Very trendy, yet classic. Literally the best coffee in the entire Bay Area in my opinion. Whenever I'm in the area I make sure to stop by here for a good cuppa. This place made me understand why people drink coffee black. You can literally taste the flavor notes in each of their coffees. No additives suck as sugar or cream needed. I always go for their…",
      "photos": [
        "https://s3-media0.fl.yelpcdn.com/bphoto/0JNOFOjqzDeESafOwelNCQ/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/jhlHPjqXH07cS0vbKkov1A/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/1uE6XZX99n2dTtDAdAYDKA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/RrSjMY8Niwi2qBX1MD79CA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/ye5ndSFZXHWYlemVWiozAA/o.jpg"
      ],
      "owner_reply": null
    },
    {
      "review_id": "lJz3aUhdaLyJlwfpDWmupw",
      "reviewer_name": "Alexander G.",
      "reviewer_location": "Honolulu, HI",
      "reviewer_stats": {
        "friends": 865,
        "reviews": 1647,
        "photos": 9960
      },
      "rating": 5.0,
      "date": "2026-08-10",
      "text": "On a recent visit to San Francisco, I wanted to start off the trip right with great coffee shortly after arrival. Thanks to a friend, Sightglass came highly recommended. We chose this large city location thanks to easy parking and a convenient stop on our drive.\n\nIt was a beautiful morning, which was easy to enjoy thanks to the high ceilings, big glass windows, and open main door. The first floor…",
      "photos": [
        "https://s3-media0.fl.yelpcdn.com/bphoto/BZM9A8iS1AhaCmdvY8Oqag/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/NBc9b5TOdxJaexoG5ZZKkA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/z6tUR2yqFLko2fbQB-hbnw/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/sXafX891jHdsEGLQ4rS4Ww/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/bp9UadjlpHnHuqr2TwSWOQ/o.jpg"
      ],
      "owner_reply": null
    }
  ],
  "review_highlights": [
    {
      "topic": "vanilla_cold_brew",
      "mention_count": 38,
      "author": "Sonya L.",
      "snippet": "I ordered the vanilla cold brew and it was probably one of the best cold brews I've had in the city."
    },
    {
      "topic": "affogato_bar",
      "mention_count": 31,
      "author": "Richie T.",
      "snippet": "And they had an affogato bar set up on the mezzanine this weekend, which is an awesome addition."
    },
    {
      "topic": "four_barrel",
      "mention_count": 36,
      "author": "Camelia N.",
      "snippet": "Sightglass isn't necessarily any better than Ritual, Four Barrel, or Blue Bottle, but it's not any worse, either."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yelp Reviews & Owner Replies",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Yelp Business & Restaurant Details

Extract full Yelp business details including address, coordinates, phone, website, menu link, hours, categories, price range, amenities, and photos.

- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/details`
- Price: $0.002 per successful request ($2.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/yelp-details/
- Documentation: https://dataguru.cc/documentation/yelp-details/

The examples find the `target` with [Yelp Business Search](#yelp-business-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `target` | string | yes | Yelp business slug (e.g. sightglass-coffee-san-francisco-7) or full Yelp business URL |

**Response fields:** `business_id`, `business_name`, `business_slug`, `url`, `is_claimed`, `is_closed`, `is_currently_open`, `rating`, `review_count`, `price_range`, `categories`, `address`, `coordinates`, `phone`, `website`, `menu_url`, `year_established`, `about`, `hours`, `amenities`, `photos`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yelp/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "business_id": "oOr6Ta5gZyDl6PyZ1cq7pg",
  "business_name": "East Village Pizza",
  "business_slug": "east-village-pizza-new-york",
  "url": "https://www.yelp.com/biz/east-village-pizza-new-york",
  "is_claimed": true,
  "is_closed": false,
  "is_currently_open": false,
  "rating": 4.1,
  "review_count": 696,
  "price_range": "$",
  "categories": [
    "Pizza"
  ],
  "address": {
    "formatted": "145 1st Ave New York, NY 10003",
    "street": "145 1st Ave",
    "city": "New York",
    "state": "NY",
    "postal_code": "10003",
    "country": "US",
    "neighborhoods": [
      "East Village"
    ]
  },
  "coordinates": {
    "latitude": 40.728184,
    "longitude": -73.985109
  },
  "phone": "+1 555-0100",
  "website": "https://www.eastvillagepizza.net",
  "menu_url": "https://www.eastvillagepizza.net/menu/",
  "year_established": "1997",
  "about": "Best pizza in Manhattan. Serving NYC since 1997 in the heart of East Village. East Village Pizza is known for classic New York slices, late-night hours, and fast delivery. Owned by Frank since 2003, with 28+ years of experience making and baking pizza in NYC. We focus on fresh ingredients, crispy crust, and authentic flavor. Whether you're looking for a quick slice, late-night pizza, or one of…",
  "hours": {
    "Mon": "11:00 AM - 4:00 AM (Next day)",
    "Tue": "11:00 AM - 4:00 AM (Next day)",
    "Wed": "11:00 AM - 4:00 AM (Next day)",
    "Thu": "11:00 AM - 11:00 PM",
    "Fri": "11:00 AM - 5:00 AM (Next day)",
    "Sat": "11:00 AM - 5:00 AM (Next day)",
    "Sun": "11:00 AM - 4:00 AM (Next day)",
    "Thu, Dec 24, 2026": "11:00 AM - 11:00 PM"
  },
  "amenities": [
    {
      "name": "Offers delivery",
      "available": true
    },
    {
      "name": "Offers take-out",
      "available": true
    },
    {
      "name": "Takes reservations",
      "available": false
    }
  ],
  "photos": [
    "https://s3-media0.fl.yelpcdn.com/businessregularlogo/rmZUhqlrJ_h5eqX0MsDGpg/ms.jpg",
    "https://s3-media0.fl.yelpcdn.com/buphoto/PGkY166aEMzcns3HhV7uaQ/s.jpg",
    "https://s3-media0.fl.yelpcdn.com/bphoto/m_q8O3vifJvbyoeTIZ2UxQ/l.jpg",
    "https://s3-media0.fl.yelpcdn.com/bphoto/gj_R5Cfrg8AXu5OCXzLyUw/l.jpg",
    "https://s3-media0.fl.yelpcdn.com/bphoto/DY4CuCKBCTsQ8i9QcMW_aQ/l.jpg"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yelp Business & Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
