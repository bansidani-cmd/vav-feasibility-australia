"""
Diagnostic pass: widen the radius and print full attributes for a few
bores, to see what fields are actually populated in this dataset,
rather than assuming depth is available everywhere.
"""

import requests

BASE_URL = "https://public-services.slip.wa.gov.au/public/rest/services/SLIP_Public_Services/Infrastructure_and_Utilities/MapServer/9/query"

WA_ANCHORS = {
    "gnangara_mound": (-31.65, 115.83),
    "kalgoorlie_goldfields": (-30.75, 121.47),
    "broome_kimberley": (-17.96, 122.23),
}

def query_nearby_bores(lat, lon, radius_m, limit=50):
    params = {
        "where": "1=1",
        "outFields": "*",
        "geometry": f"{lon},{lat}",
        "geometryType": "esriGeometryPoint",
        "distance": radius_m,
        "units": "esriSRUnit_Meter",
        "inSR": 4326,
        "outSR": 4326,
        "f": "json",
        "resultRecordCount": limit,
    }
    resp = requests.get(BASE_URL, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json().get("features", [])

if __name__ == "__main__":
    for name, (lat, lon) in WA_ANCHORS.items():
        features = query_nearby_bores(lat, lon, radius_m=50000)
        print(f"\n{name}: {len(features)} bores within 50km")
        for f in features[:5]:
            print(f"  {f['attributes']}")