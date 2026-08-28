"""
Monte Carlo uncertainty propagation on the economics model. Every
input (pump efficiency, electricity price, excavation rate, bore
drilling rate) has been sitting at a single point estimate. This runs
thousands of randomized trials across each input's real range and
reports payback as a distribution, not a point guess.
"""

import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

RHO, G = 1000, 9.81
N_TRIALS = 10000

# Ranges sourced earlier in this project, not invented here
ETA_RANGE = (0.55, 0.70)
PRICE_RANGE = (0.20, 0.40)
BORE_DRILL_RANGE = (150, 300)
EXCAVATION_RANGE = (150, 350)
VAV_DIAMETER = 3


def run_trial(depth_m):
    eta = random.uniform(*ETA_RANGE)
    price = random.uniform(*PRICE_RANGE)
    drill_rate = random.uniform(*BORE_DRILL_RANGE)
    excavation_rate = random.uniform(*EXCAVATION_RANGE)

    energy_per_m3 = (RHO * G * depth_m / eta) / 3_600_000
    annual_cost = energy_per_m3 * 50 * price * 365  # 50,000 L/day
    vav_cost = 3.14159 * (VAV_DIAMETER / 2) ** 2 * depth_m * excavation_rate
    bore_cost = depth_m * drill_rate + 3000

    return (vav_cost - bore_cost) / annual_cost


def percentile(data, p):
    data = sorted(data)
    k = int(len(data) * p)
    return data[min(k, len(data) - 1)]


if __name__ == "__main__":
    for key, r in REGIONS.items():
        depth = r.get("typical_depth_to_water_m")
        if depth is None or r["aquifer_type"] != "unconfined" or depth > 35:
            continue
        results = [run_trial(depth) for _ in range(N_TRIALS)]
        p5, p50, p95 = percentile(results, 0.05), percentile(results, 0.5), percentile(results, 0.95)
        print(f"{r['location']}: payback 5th={p5:.0f}y, median={p50:.0f}y, 95th={p95:.0f}y")