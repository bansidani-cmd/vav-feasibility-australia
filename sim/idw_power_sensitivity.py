"""
Tests whether power=2 (the exponent in inverse-distance weighting) was
actually the best choice, using the same leave-one-out cross-validation
already built, just parametrized across a range of power values instead
of assumed fixed.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS
from interpolate import COORDS, anchor_score

def idw(lat, lon, anchors, power):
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
    all_anchors = [(key, COORDS[key], anchor_score(key, REGIONS[key])) for key in REGIONS if key in COORDS]

    print(f"{'Power':>6s} {'Mean abs error':>16s}")
    for power in [1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 20.0]:
        errors = []
        for key, coords, actual in all_anchors:
            others = [(c, v) for k, c, v in all_anchors if k != key]
            predicted = idw(coords[0], coords[1], others, power)
            errors.append(abs(predicted - actual))
        mae = sum(errors) / len(errors)
        print(f"{power:6.1f} {mae:16.2f}")