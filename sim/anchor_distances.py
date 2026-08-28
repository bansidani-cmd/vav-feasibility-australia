"""
Pairwise distance between every anchor. If the monotonic error decrease
in idw_power_sensitivity.py is driven by one or two anchors sitting
unusually close together, rather than a real geographic trend, this
will show it directly.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS
from interpolate import COORDS

def km_distance(lat1, lon1, lat2, lon2):
    d_lat = (lat1 - lat2) * 111
    d_lon = (lon1 - lon2) * 111 * ((lat1 + lat2) / 2 * 3.14159 / 180)
    return (d_lat ** 2 + d_lon ** 2) ** 0.5

if __name__ == "__main__":
    keys = list(COORDS.keys())
    pairs = []
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            k1, k2 = keys[i], keys[j]
            d = km_distance(*COORDS[k1], *COORDS[k2])
            pairs.append((d, REGIONS[k1]["location"], REGIONS[k2]["location"]))

    pairs.sort()
    print("Closest anchor pairs:")
    for d, name1, name2 in pairs[:5]:
        print(f"  {d:6.0f}km: {name1} <-> {name2}")