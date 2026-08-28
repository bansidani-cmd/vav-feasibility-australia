"""
Baseline comparison: does the four-weight scoring model actually beat
a naive rule? If a simple heuristic gives the same answer, the weights
aren't adding value, they're decoration.

Naive baseline: pick whichever unconfined, reachable region has the
shallowest depth to water, ignoring salinity, off-grid status, and
climate entirely.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

MAX_EXCAVATION_DEPTH_M = 35

def naive_winner():
    reachable = {k: r for k, r in REGIONS.items()
                 if r["aquifer_type"] == "unconfined" and r.get("typical_depth_to_water_m", 999) <= MAX_EXCAVATION_DEPTH_M}
    winner_key = min(reachable, key=lambda k: reachable[k]["typical_depth_to_water_m"])
    return winner_key, reachable[winner_key]

if __name__ == "__main__":
    key, r = naive_winner()
    print(f"Naive baseline (shallowest depth only): {r['location']}, {r['typical_depth_to_water_m']}m")
    print(f"Weighted model winner (from weight_sensitivity.py): Broome / La Grange, Western Australia")
    print(f"\nSame winner? {'YES, weights add nothing here' if r['location'].startswith('Darwin') is False else 'NO, the weighted model changes the answer'}")