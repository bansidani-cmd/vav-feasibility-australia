"""
Scores all four technologies (vav, virda, surangam, tanka) per region
and exports viewer/regions.json for the map.
"""

import json
import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from au_regions import REGIONS

MAX_EXCAVATION_DEPTH_M = 35
DEPTH_WEIGHT = 50
SALINITY_PENALTY = 30
OFF_GRID_BONUS = 15
MONSOONAL_BONUS = 15
MONSOONAL_REGIONS = {"darwin_top_end", "broome_kimberley"}

RHO, G, ETA = 1000, 9.81, 0.65
ELECTRICITY_PRICE = 0.30
BORE_DRILL_PER_M = 200
BORE_FIXED_GRID = 3000
VAV_DIAMETER = 3
VAV_COST_PER_M3 = 300
VIRDA_DEPTH_M = 3.3

# Tanka is essentially universal: a family can live a year on as little
# as 100mm annual rainfall with careful collection (India Water Portal /
# Thar Desert sources). Every Australian region in this dataset exceeds
# that, so tanka viability isn't gated by aquifer geology at all, only
# by whether a catchment surface exists, which any settlement has.
TANKA_MIN_RAINFALL_MM = 100


def energy_per_m3_kwh(depth):
    return (RHO * G * depth / ETA) / 3_600_000


def annual_pumping_cost(depth, litres_per_day=50_000):
    return energy_per_m3_kwh(depth) * (litres_per_day / 1000) * ELECTRICITY_PRICE * 365


def vav_capital_cost(depth):
    return math.pi * (VAV_DIAMETER / 2) ** 2 * depth * VAV_COST_PER_M3


def bore_capital_cost(depth):
    return depth * BORE_DRILL_PER_M + BORE_FIXED_GRID


def score_vav(r):
    depth = r.get("typical_depth_to_water_m")
    if r["aquifer_type"] not in ("unconfined",) or depth is None or depth > MAX_EXCAVATION_DEPTH_M:
        return {"applicable": False, "score": 0, "economics": None}

    score = (MAX_EXCAVATION_DEPTH_M - depth) / MAX_EXCAVATION_DEPTH_M * DEPTH_WEIGHT
    if r["salinity_issue"]:
        score -= SALINITY_PENALTY
    if r["off_grid"]:
        score += OFF_GRID_BONUS
    if r.get("_key") in MONSOONAL_REGIONS:
        score += MONSOONAL_BONUS
    score = max(0, min(100, round(score, 1)))

    annual_cost = annual_pumping_cost(depth)
    vav_cost = vav_capital_cost(depth)
    bore_cost = bore_capital_cost(depth)

    return {
        "applicable": True,
        "score": score,
        "economics": {
            "annual_pumping_cost": round(annual_cost),
            "vav_capital_cost": round(vav_cost),
            "bore_capital_cost": round(bore_cost),
            "payback_years": round((vav_cost - bore_cost) / annual_cost, 1),
        },
    }


def score_virda(r):
    if r["salinity_issue"] and r.get("freshwater_lens_confirmed", False):
        return {"applicable": True, "depth_m": VIRDA_DEPTH_M, "note": "confirmed freshwater lens, shallow skimming well viable"}
    return {"applicable": False, "depth_m": None, "note": None}


def score_surangam(r):
    if r.get("terrain") == "hilly":
        confirmed = r.get("typical_depth_to_water_m") is not None
        return {"applicable": True, "confirmed": confirmed, "note": "hilly terrain fits a horizontal intercept" + ("" if confirmed else ", but shallow perched water table depth is unconfirmed")}
    return {"applicable": False, "confirmed": False, "note": "flat terrain, a surangam has nothing to intercept"}


def score_tanka(r):
    # Universal: not gated by aquifer or terrain, only by catchment existing
    return {"applicable": True, "note": "sealed underground cistern, works off any roof or catchment, minimal evaporation loss"}


if __name__ == "__main__":
    output = {}
    for key, r in REGIONS.items():
        r["_key"] = key
        result = {
            "vav": score_vav(r),
            "virda": score_virda(r),
            "surangam": score_surangam(r),
            "tanka": score_tanka(r),
        }
        del r["_key"]
        output[key] = {**r, **result}

        applicable = [t for t in ("vav", "virda", "surangam", "tanka") if result[t]["applicable"]]
        print(f"{r['location']}: {', '.join(applicable)}")
        if result["vav"]["applicable"]:
            print(f"  vav score {result['vav']['score']}/100, payback {result['vav']['economics']['payback_years']}y")

    out_path = Path(__file__).resolve().parent.parent / "viewer" / "regions.json"
    out_path.write_text(json.dumps(output, indent=2))
    print(f"\nWrote {out_path}")