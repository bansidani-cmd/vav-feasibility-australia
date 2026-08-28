"""
Tightest reasonable radius: find the contour values actually closest
to the exact Gnangara anchor coordinate, not everything within a
broader neighbourhood.
"""

import requests

BASE_URL = "https://public-services.slip.wa.gov.au/public/rest/services/SLIP_Public_Services/Environment/MapServer/68/query"

GNANGARA_ANCHOR = (-31.65, 115.83)

def nearby_contours(lat, lon, radius_m):
    params = {
        "where": "1=1",
        "outFields": "contour",
        "geometry": f"{lon},{lat}",
        "geometryType": "esriGeometryPoint",
        "distance": radius_m,
        "units": "esriSRUnit_Meter",
        "inSR": 4326,
        "outSR": 4326,
        "f": "json",
        "resultRecordCount": 500,
        "returnDistinctValues": True,
    }
    resp = requests.get(BASE_URL, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json().get("features", [])

if __name__ == "__main__":
    for radius in [100, 250, 500]:
        features = nearby_contours(*GNANGARA_ANCHOR, radius)
        values = sorted(set(round(f["attributes"]["contour"], 1) for f in features))
        print(f"Radius {radius}m: {values}")