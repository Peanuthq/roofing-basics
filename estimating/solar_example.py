#!/usr/bin/env python3
"""
Tiny Google Solar example: address (or lat/lng) in, squares and pitch out.

No extra installs. Python 3.8+ only.

Setup:
  1. In the Google Cloud console, make a project with billing on.
  2. Enable the "Solar API" (and the "Geocoding API" if you want to pass an address).
  3. Create an API key. Restrict it to those two APIs.
  4. Put the key in an environment variable. Never paste it into this file.

       export GOOGLE_SOLAR_API_KEY="your-key-here"

Run it:
  python3 solar_example.py                          # a public landmark (Utah State Capitol)
  python3 solar_example.py 40.7774 -111.8882        # any latitude / longitude
  python3 solar_example.py "350 N State St, Salt Lake City, UT"   # an address (needs Geocoding API)

The default point is a public building, not a house. A big, cut-up public roof like
that is a good way to see the "too many facets" warning in action.

What you get: roof area, squares (no waste), predominant pitch, facet count, and
warnings. What you DON'T get: ridge, hip, valley, eave or rake lengths. Google gives
a rectangle around each roof plane, not its real outline, so those lengths can't be
computed from this data. Get them from a real measurement report.
"""

import json
import math
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

SQM_TO_SQFT = 10.763910416709722
DEFAULT_POINT = (40.7774, -111.8882)  # Utah State Capitol, a public landmark
MAX_TRUSTED_FACETS = 8


def get_key():
    key = os.environ.get("GOOGLE_SOLAR_API_KEY")
    if not key:
        sys.exit("Set GOOGLE_SOLAR_API_KEY first (see the top of this file).")
    return key


def get_json(url):
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            sys.exit("Google found no building within about 50 m of that point. "
                     "Common on new builds, or when the pin is on the street.")
        sys.exit(f"Google returned HTTP {e.code}: {e.read().decode('utf-8')[:300]}")


def geocode(address, key):
    url = "https://maps.googleapis.com/maps/api/geocode/json?" + urllib.parse.urlencode(
        {"address": address, "key": key}
    )
    data = get_json(url)
    if data.get("status") != "OK" or not data.get("results"):
        sys.exit(f"Couldn't geocode that address (status: {data.get('status')}).")
    loc = data["results"][0]["geometry"]["location"]
    return loc["lat"], loc["lng"]


def building_insights(lat, lng, key):
    url = "https://solar.googleapis.com/v1/buildingInsights:findClosest?" + urllib.parse.urlencode(
        {
            "location.latitude": lat,
            "location.longitude": lng,
            # MEDIUM, not HIGH: asking for HIGH makes Google say "not found" on a lot
            # of rural addresses instead of giving you a lower-quality answer.
            "requiredQuality": "MEDIUM",
            "key": key,
        }
    )
    return get_json(url)


def pitch_from_degrees(deg):
    """Slope in degrees -> rise over 12. 26.57 degrees -> '6/12'."""
    if deg <= 0.5:
        return "0/12"
    rise = round(12 * math.tan(math.radians(deg)), 1)
    return f"{rise:g}/12"


def summarize(insights):
    potential = insights.get("solarPotential", {})
    segments = potential.get("roofSegmentStats", [])

    total_sqft = 0.0
    area_by_pitch = {}
    facets = 0
    for seg in segments:
        area_m2 = seg.get("stats", {}).get("areaMeters2", 0) or 0
        if area_m2 <= 0:
            continue
        sqft = area_m2 * SQM_TO_SQFT
        pitch = pitch_from_degrees(seg.get("pitchDegrees", 0) or 0)
        total_sqft += sqft
        area_by_pitch[pitch] = area_by_pitch.get(pitch, 0) + sqft
        facets += 1

    # Predominant pitch = the pitch covering the MOST AREA, not the most common one.
    predominant = max(area_by_pitch, key=area_by_pitch.get) if area_by_pitch else None
    ground_sqft = (potential.get("wholeRoofStats", {}).get("groundAreaMeters2", 0) or 0) * SQM_TO_SQFT
    squares = total_sqft / 100

    warnings = []
    if facets == 0:
        warnings.append("No usable roof planes came back.")
    if facets > MAX_TRUSTED_FACETS:
        warnings.append(f"{facets} facets. Solar's area is unreliable on cut-up roofs. "
                        "Don't estimate from this without a real measurement.")
    if 0 < squares < 5:
        warnings.append("Very small. Google may have grabbed a shed or garage, not the house.")
    if squares > 80:
        warnings.append("Very large for a house. May be several buildings or a commercial roof.")
    if ground_sqft > 0 and total_sqft < ground_sqft * 0.98:
        warnings.append("Sloped area is smaller than the footprint. Google missed part of the roof.")

    return {
        "roof_area_sqft": round(total_sqft),
        "squares_no_waste": round(squares, 2),
        "predominant_pitch": predominant,
        "pitch_breakdown_sqft": {k: round(v) for k, v in sorted(area_by_pitch.items())},
        "facets": facets,
        "footprint_sqft": round(ground_sqft),
        "imagery_quality": insights.get("imageryQuality"),
        "warnings": warnings,
    }


def main():
    key = get_key()
    args = sys.argv[1:]
    if len(args) == 2:
        lat, lng = float(args[0]), float(args[1])
    elif len(args) == 1:
        lat, lng = geocode(args[0], key)
    else:
        lat, lng = DEFAULT_POINT

    result = summarize(building_insights(lat, lng, key))

    print(f"Point:              {lat:.5f}, {lng:.5f}")
    print(f"Roof area:          {result['roof_area_sqft']:,} sq ft")
    print(f"Squares (no waste): {result['squares_no_waste']}")
    print(f"Predominant pitch:  {result['predominant_pitch']}")
    print(f"Facets:             {result['facets']}")
    print(f"Imagery quality:    {result['imagery_quality']}  (doesn't predict accuracy)")
    print("Pitch breakdown:    " + ", ".join(f"{p}: {a:,} sq ft" for p, a in result["pitch_breakdown_sqft"].items()))
    print("Lengths (eave, rake, ridge, hip, valley): NOT AVAILABLE from Solar. Use a measurement report.")
    for w in result["warnings"]:
        print(f"WARNING: {w}")
    print("\nThis is approximate. Verify with a measurement report or a tape before ordering or submitting.")


if __name__ == "__main__":
    main()
