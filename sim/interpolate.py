"""
Inverse-distance weighting spatial interpolation, filtered to a hand-
traced mainland Australia coastline so the surface doesn't bleed color
into the ocean. The coastline below is a simplified approximation
traced from known coastal landmarks, not a survey-grade boundary.
"""

import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

COORDS = {
    "gnangara_mound": (-31.65, 115.83),
    "great_artesian_basin": (-23.44, 144.25),
    "murray_darling_alluvium": (-34.29, 146.05),
    "darwin_top_end": (-12.55, 131.0),
    "alice_springs_mereenie": (-23.7, 133.88),
    "adelaide_plains": (-34.7, 138.6),
    "broome_kimberley": (-17.96, 122.23),
    "kalgoorlie_goldfields": (-30.75, 121.47),
    "adelaide_hills": (-34.97, 138.8),
}

# Simplified mainland outline, (lon, lat) pairs, roughly clockwise from
# Cape York. Hand-traced approximation, not survey-grade.
AUSTRALIA_OUTLINE = [
    (142.5, -10.7), (141.0, -12.5), (138.0, -17.0), (136.5, -12.0),
    (130.8, -12.4), (127.0, -14.5), (122.2, -18.0), (118.6, -20.3),
    (114.1, -21.8), (113.5, -25.9), (114.6, -28.8), (115.7, -32.0),
    (115.1, -34.4), (117.9, -35.0), (124.0, -32.5), (129.0, -31.6),
    (133.7, -32.1), (135.8, -34.9), (138.5, -35.0), (139.8, -36.9),
    (141.6, -38.3), (144.9, -38.3), (146.4, -39.1), (148.8, -37.8),
    (150.1, -35.3), (151.3, -33.8), (151.8, -32.9), (153.1, -30.3),
    (153.4, -27.5), (153.2, -25.3), (150.8, -23.4), (149.2, -21.1),
    (146.8, -19.3), (145.8, -16.9), (142.5, -10.7),
]


def point_in_polygon(lat, lon, polygon):
    """Standard ray-casting test. polygon is a list of (lon, lat) pairs."""
    inside = False
    n = len(polygon)
    j = n - 1
    for i in range(n):
        xi, yi = polygon[i]
        xj, yj = polygon[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def anchor_score(key, r):
    """
    Was previously its own simplified reimplementation of the scoring
    formula, now imports the real one directly so the map's heat
    surface can never silently drift out of sync with score.py.
    """
    from score import score_vav
    r_with_key = {**r, "_key": key}
    result = score_vav(r_with_key)
    return result["score"] if result["applicable"] else 0


def idw(lat, lon, anchors, power=2):
    num, den = 0, 0
    for (alat, alon), value in anchors:
        dist = ((lat - alat) ** 2 + (lon - alon) ** 2) ** 0.5
        if dist < 0.001:
            return value
        w = 1 / (dist ** power)
        num += w * value
        den += w
    return num / den


if __name__ == "__main__":
    anchors = [(COORDS[k], anchor_score(k, r)) for k, r in REGIONS.items() if k in COORDS]

    lat_range = [-43 + i * 0.5 for i in range(int((43 - 10) / 0.5))]
    lon_range = [112 + i * 0.5 for i in range(int((154 - 112) / 0.5))]

    grid = []
    skipped_ocean = 0
    for lat in lat_range:
        for lon in lon_range:
            if not point_in_polygon(lat, lon, AUSTRALIA_OUTLINE):
                skipped_ocean += 1
                continue
            score = idw(lat, lon, anchors)
            if score > 5:
                grid.append({"lat": round(lat, 2), "lon": round(lon, 2), "score": round(score, 1)})

    out_path = Path(__file__).resolve().parent.parent / "viewer" / "surface.json"
    out_path.write_text(json.dumps(grid))
    print(f"Wrote {len(grid)} land cells to {out_path} ({skipped_ocean} ocean cells excluded)")