"""
Leave-one-out cross-validation of the IDW surface. Drops each anchor,
re-interpolates a score at its exact location using only the other 8,
and compares against its real known score. This is the honest check
of how much to trust the surface between anchors, not just an
assumption that interpolation works.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS
from interpolate import COORDS, anchor_score, idw

if __name__ == "__main__":
    all_anchors = [(key, COORDS[key], anchor_score(key, REGIONS[key])) for key in REGIONS if key in COORDS]

    errors = []
    print(f"{'Region':40s} {'Actual':>8s} {'Predicted':>10s} {'Error':>8s}")
    for key, coords, actual in all_anchors:
        others = [(c, v) for k, c, v in all_anchors if k != key]
        predicted = idw(coords[0], coords[1], others)
        error = abs(predicted - actual)
        errors.append(error)
        print(f"{REGIONS[key]['location']:40s} {actual:8.1f} {predicted:10.1f} {error:8.1f}")

    print(f"\nMean absolute error: {sum(errors)/len(errors):.1f}")
    print(f"Max error: {max(errors):.1f}")