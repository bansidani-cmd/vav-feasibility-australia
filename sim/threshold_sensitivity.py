"""
Sensitivity of the reachability threshold (MAX_EXCAVATION_DEPTH_M).
35m was chosen as a modest allowance above Rani ki Vav's real 28m
precedent, but never tested. This shows how many regions flip from
unreachable to reachable as the threshold moves, so the choice is
visible rather than hidden.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

if __name__ == "__main__":
    for threshold in [20, 25, 28, 30, 35, 40, 50]:
        reachable = [r["location"] for r in REGIONS.values()
                     if r["aquifer_type"] == "unconfined" and r.get("typical_depth_to_water_m", 999) <= threshold]
        print(f"Threshold {threshold}m: {len(reachable)} regions reachable -> {reachable}")