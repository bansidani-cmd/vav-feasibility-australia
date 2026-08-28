"""
Prints the scale comparison between Rani ki Vav and Aboriginal soak wells.
Same solution to the same problem (access groundwater below a dropping
surface), arrived at independently, at very different scales.
"""

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))
from soak_wells import SOAK_WELLS, COMPARISON

print("Two independent solutions to the same problem: reach groundwater as it drops.\n")

for name, d in COMPARISON.items():
    label = name.replace("_", " ").title()
    print(f"{label}: max depth {d['max_depth_m']}m")
    print(f"  {d['construction']}\n")

ratio = COMPARISON["rani_ki_vav"]["max_depth_m"] / COMPARISON["soak_well"]["max_depth_m"]
print(f"Rani ki Vav reaches about {ratio:.1f}x deeper than a typical soak well.")
print(f"\nSoak well knowledge system: {SOAK_WELLS['knowledge_system']}")