from dataclasses import dataclass, asdict
from typing import List, Tuple
import math
import json
import argparse
import requests
import sys

@dataclass
class POI:
    id: int
    osm_type: str
    name: str
    lat: float
    lon: float
    tags: dict

def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def geocode(address: str, user_agent: str):
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": address, "format": "jsonv2", "limit": 1}
    headers = {"User-Agent": user_agent}
    r = requests.get(url, params=params, headers=headers, timeout=10)
    r.raise_for_status()
    data = r.json()
    if not data:
        return None
    return float(data[0]["lat"]), float(data[0]["lon"])

def overpass_search(lat: float, lon: float, radius_m: int, user_agent: str):
    # ask for nodes/ways/relations around point, return JSON with centers for ways/relations
    q = f"""
[out:json][timeout:25];
(
  node(around:{radius_m},{lat},{lon});
  way(around:{radius_m},{lat},{lon});
  relation(around:{radius_m},{lat},{lon});
);
out center;
"""
    url = "https://overpass-api.de/api/interpreter"
    headers = {"User-Agent": user_agent, "Content-Type": "text/plain"}
    r = requests.post(url, data=q.encode("utf-8"), headers=headers, timeout=60)
    r.raise_for_status()
    return r.json().get("elements", [])

def build_pois(elements) -> List[POI]:
    pois = []
    for el in elements:
        tags = el.get("tags", {})
        name = tags.get("name", "")
        if el["type"] == "node":
            lat = el.get("lat")
            lon = el.get("lon")
        else:
            center = el.get("center")
            if not center:
                continue
            lat = center.get("lat")
            lon = center.get("lon")
        pois.append(POI(id=el.get("id"), osm_type=el.get("type"), name=name, lat=lat, lon=lon, tags=tags))
    return pois

def filter_by_keywords(pois: List[POI], keywords: List[str]):
    if not keywords:
        return pois
    ks = [k.lower() for k in keywords]
    out = []
    for p in pois:
        hay = " ".join([p.name or ""] + [f"{k} {v}" for k, v in (p.tags or {}).items()]).lower()
        if any(k in hay for k in ks):
            out.append(p)
    return out

def main():
    parser = argparse.ArgumentParser(description="Search OSM POIs by address and keywords (terminal only).")
    parser.add_argument("address", help="Address to center the search on (quoted if needed).")
    parser.add_argument("-k", "--keyword", action="append", help="Keyword to filter POIs (can be repeated).")
    parser.add_argument("-r", "--radius", type=float, default=2.0, help="Search radius in kilometers (default 2.0).")
    parser.add_argument("-l", "--limit", type=int, default=50, help="Maximum number of results to print.")
    parser.add_argument("--user-agent", default="poi_search_script/1.0 (contact@example.com)", help="User-Agent for OSM queries.")
    parser.add_argument("--json", action="store_true", help="Output results as JSON.")
    args = parser.parse_args()

    try:
        center = geocode(args.address, args.user_agent)
    except Exception as e:
        print("Geocoding failed:", e, file=sys.stderr)
        sys.exit(1)
    if not center:
        print("Address not found.", file=sys.stderr)
        sys.exit(1)

    lat, lon = center
    radius_m = int(args.radius * 1000)
    try:
        elements = overpass_search(lat, lon, radius_m, args.user_agent)
    except Exception as e:
        print("Overpass query failed:", e, file=sys.stderr)
        sys.exit(1)

    pois = build_pois(elements)
    pois = filter_by_keywords(pois, args.keyword or [])

    # compute distances and sort
    results = []
    for p in pois:
        d = haversine(lat, lon, p.lat, p.lon)
        results.append((p, d))
    results.sort(key=lambda x: x[1])

    if args.json:
        exported = [asdict(p) | {"distance_km": d} for p, d in results[: args.limit]]
        print(json.dumps(exported, indent=2, ensure_ascii=False))
        return

    print(f"Center: {lat:.6f}, {lon:.6f}  (address: {args.address})")
    print(f"Found {len(results)} POIs in {args.radius} km (showing up to {args.limit}):\n")
    for p, d in results[: args.limit]:
        display_name = p.name or ", ".join([f"{k}={v}" for k, v in (p.tags or {}).items()][:3])
        print(f"- {display_name} [{p.osm_type}/{p.id}] {d:.2f} km  at ({p.lat:.6f}, {p.lon:.6f})")



if __name__ == "__main__":
    main()
