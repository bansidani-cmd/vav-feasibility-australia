"""
All water-access options normalized to the same unit: dollars per
cubic metre delivered, amortized over a fixed 20-year evaluation
period. This is the only way to honestly compare a one-off capital
cost (vav, bore) against per-litre operating figures (MAR).
"""

import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

EVAL_YEARS = 20
DAILY_LITRES = 50_000
ANNUAL_M3 = (DAILY_LITRES / 1000) * 365

RHO, G, ETA = 1000, 9.81, 0.65
ELECTRICITY_PRICE = 0.30
BORE_DRILL_PER_M = 200
BORE_FIXED_GRID = 3000
VAV_DIAMETER = 3
VAV_COST_PER_M3_EXCAVATION = 300

# MAR sourced earlier: US$0.04-0.36 per m3 levelised, real Australian schemes
MAR_LOW_USD = 0.04
MAR_HIGH_USD = 0.36

def lifecycle_cost_per_m3(depth_m):
    energy_per_m3 = (RHO * G * depth_m / ETA) / 3_600_000
    annual_opex = energy_per_m3 * ANNUAL_M3 * ELECTRICITY_PRICE
    bore_capital = depth_m * BORE_DRILL_PER_M + BORE_FIXED_GRID
    vav_capital = math.pi * (VAV_DIAMETER / 2) ** 2 * depth_m * VAV_COST_PER_M3_EXCAVATION

    total_m3_delivered = ANNUAL_M3 * EVAL_YEARS
    bore_total_cost = bore_capital + annual_opex * EVAL_YEARS
    vav_total_cost = vav_capital  # zero ongoing energy cost

    return {
        "bore_per_m3": bore_total_cost / total_m3_delivered,
        "vav_per_m3": vav_total_cost / total_m3_delivered,
    }

if __name__ == "__main__":
    print(f"{'Region':40s} {'Bore $/m3':>10s} {'Vav $/m3':>10s}")
    for key, r in REGIONS.items():
        depth = r.get("typical_depth_to_water_m")
        if r["aquifer_type"] != "unconfined" or depth is None or depth > 35:
            continue
        result = lifecycle_cost_per_m3(depth)
        print(f"{r['location']:40s} {result['bore_per_m3']:10.3f} {result['vav_per_m3']:10.3f}")

    print(f"\nManaged aquifer recharge (sourced, real Australian schemes): ${MAR_LOW_USD:.2f} - ${MAR_HIGH_USD:.2f} per m3")
    print("Note: MAR adds water rather than just accessing it, not a fully apples to apples comparison, but same units for scale")