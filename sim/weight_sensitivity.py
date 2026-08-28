"""
Weight sensitivity analysis on the vav scoring model. The four scoring
weights (DEPTH_WEIGHT, SALINITY_PENALTY, OFF_GRID_BONUS, MONSOONAL_BONUS
in score.py) were chosen by judgement, not derived. This tests whether
the resulting region ranking is robust to that choice, by randomly
perturbing all four weights across a realistic range and checking how
often each region ends up in first place.

This is standard practice in multi-criteria decision analysis: a
ranking that only holds for one specific set of weights is a fragile
result, not a finding.
"""

import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

MAX_EXCAVATION_DEPTH_M = 35
N_TRIALS = 5000
MONSOONAL_REGIONS = {"darwin_top_end", "broome_kimberley"}

# Base weights, +/- 50% perturbation range each trial
BASE_WEIGHTS = {"depth": 50, "salinity": 30, "off_grid": 15, "monsoonal": 15}


def score_with_weights(r, key, w):
    depth = r.get("typical_depth_to_water_m")
    if r["aquifer_type"] != "unconfined" or depth is None or depth > MAX_EXCAVATION_DEPTH_M:
        return None
    score = (MAX_EXCAVATION_DEPTH_M - depth) / MAX_EXCAVATION_DEPTH_M * w["depth"]
    if r["salinity_issue"]:
        score -= w["salinity"]
    if r["off_grid"]:
        score += w["off_grid"]
    if key in MONSOONAL_REGIONS:
        score += w["monsoonal"]
    return max(0, score)


def random_weights():
    return {k: v * random.uniform(0.5, 1.5) for k, v in BASE_WEIGHTS.items()}


if __name__ == "__main__":
    reachable = [k for k, r in REGIONS.items()
                 if r["aquifer_type"] == "unconfined" and r.get("typical_depth_to_water_m", 999) <= MAX_EXCAVATION_DEPTH_M]

    first_place_counts = {k: 0 for k in reachable}

    for _ in range(N_TRIALS):
        w = random_weights()
        scores = {k: score_with_weights(REGIONS[k], k, w) for k in reachable}
        winner = max(scores, key=scores.get)
        first_place_counts[winner] += 1

    print(f"Across {N_TRIALS} trials, weights perturbed +/-50% each:\n")
    for k, count in sorted(first_place_counts.items(), key=lambda x: -x[1]):
        pct = count / N_TRIALS * 100
        print(f"  {REGIONS[k]['location']}: ranked #1 in {pct:.1f}% of trials")