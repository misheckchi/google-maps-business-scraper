import argparse
import csv
import os
import time
from typing import Dict, List, Optional

import requests
from dotenv import load_dotenv
from tqdm import tqdm


PLACES_TEXTSEARCH_URL = "https://maps.googleapis.com/maps/api/place/textsearch/json"
PLACES_DETAILS_URL = "https://maps.googleapis.com/maps/api/place/details/json"


def load_api_key(arg_key: Optional[str]) -> str:
    if arg_key:
        return arg_key
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise SystemExit("Google API key not found. Set GOOGLE_API_KEY or pass --api-key")
    return api_key


def text_search(query: str, api_key: str, location: Optional[str] = None, radius: Optional[int] = None, pagetoken: Optional[str] = None) -> Dict:
    params = {"query": query, "key": api_key}
    if location:
        params["location"] = location
    if radius:
        params["radius"] = radius
    if pagetoken:
        params["pagetoken"] = pagetoken

    resp = requests.get(PLACES_TEXTSEARCH_URL, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json()


def place_details(place_id: str, api_key: str) -> Dict:
    fields = ",".join([
        "name",
        "formatted_address",
        "formatted_phone_number",
        "website",
        "rating",
        "user_ratings_total",
        "opening_hours",
        "geometry",
        "types",
    ])
    params = {"place_id": place_id, "fields": fields, "key": api_key}
    resp = requests.get(PLACES_DETAILS_URL, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data.get("result", {})


def flatten_place(search_item: Dict, detail: Dict) -> Dict:
    return {
        "place_id": search_item.get("place_id") or detail.get("place_id"),
        "name": search_item.get("name") or detail.get("name"),
        "address": detail.get("formatted_address") or search_item.get("formatted_address"),
        "phone": detail.get("formatted_phone_number") or "",
        "website": detail.get("website") or "",
        "rating": detail.get("rating") or search_item.get("rating") or "",
        "user_ratings_total": detail.get("user_ratings_total") or "",
        "types": ",".join(detail.get("types", []) or search_item.get("types", [])),
        "lat": detail.get("geometry", {}).get("location", {}).get("lat") or search_item.get("geometry", {}).get("location", {}).get("lat"),
        "lng": detail.get("geometry", {}).get("location", {}).get("lng") or search_item.get("geometry", {}).get("location", {}).get("lng"),
    }


def run_query(query: str, api_key: str, location: Optional[str], radius: Optional[int], max_results: int) -> List[Dict]:
    results: List[Dict] = []
    pagetoken = None
    pbar = tqdm(total=max_results, desc="Fetching places")
    while len(results) < max_results:
        data = text_search(query, api_key, location=location, radius=radius, pagetoken=pagetoken)
        items = data.get("results", [])
        for it in items:
            if len(results) >= max_results:
                break
            pid = it.get("place_id")
            try:
                detail = place_details(pid, api_key)
            except Exception:
                detail = {}
            results.append(flatten_place(it, detail))
            pbar.update(1)

        pagetoken = data.get("next_page_token")
        if not pagetoken:
            break
        # next_page_token needs a short delay before it becomes valid
        time.sleep(2)

    pbar.close()
    return results


def write_csv(path: str, places: List[Dict]):
    if not places:
        print("No results to write")
        return
    fieldnames = list(places[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in places:
            writer.writerow(p)


def main():
    parser = argparse.ArgumentParser(description="Google Places business exporter")
    parser.add_argument("--query", required=True, help="Search query, e.g. 'coffee shops in Seattle'")
    parser.add_argument("--api-key", help="Google API key (overrides .env)")
    parser.add_argument("--location", help="Lat,lng to bias results (e.g. 47.6,-122.33)")
    parser.add_argument("--radius", type=int, help="Radius in meters to bias nearby results")
    parser.add_argument("--max-results", type=int, default=100, help="Max number of places to fetch")
    parser.add_argument("--output", default="places.csv", help="CSV output path")

    args = parser.parse_args()
    api_key = load_api_key(args.api_key)

    places = run_query(args.query, api_key, args.location, args.radius, args.max_results)
    write_csv(args.output, places)
    print(f"Wrote {len(places)} places to {args.output}")


if __name__ == "__main__":
    main()
