"""
Exact breakeven analysis, not random trials. Solves directly for the
off-grid bonus weight at which Darwin would overtake Broome, given
Darwin's structural depth advantage. This is the actual reason the
weight_sensitivity.py trial came back 100%, it isn't luck, it's an
algebraic gap between the two contenders.
"""

MAX_EXCAVATION_DEPTH_M = 35
BASE_DEPTH_WEIGHT = 50
BASE_OFF_GRID_BONUS = 15

darwin_depth = 8
broome_depth = 10

def depth_score(depth, weight):
    return (MAX_EXCAVATION_DEPTH_M - depth) / MAX_EXCAVATION_DEPTH_M * weight

if __name__ == "__main__":
    darwin_advantage_per_weight_unit = (depth_score(darwin_depth, 1) - depth_score(broome_depth, 1))
    breakeven_off_grid_bonus = darwin_advantage_per_weight_unit * BASE_DEPTH_WEIGHT

    print(f"Darwin's depth-score edge over Broome, per unit of depth weight: {darwin_advantage_per_weight_unit:.4f}")
    print(f"At the base depth weight ({BASE_DEPTH_WEIGHT}), that edge is worth: {breakeven_off_grid_bonus:.2f} points")
    print(f"Current off-grid bonus: {BASE_OFF_GRID_BONUS}")
    print(f"\nDarwin would need the off-grid bonus reduced to below {breakeven_off_grid_bonus:.2f}")
    print(f"(currently {BASE_OFF_GRID_BONUS}, {breakeven_off_grid_bonus / BASE_OFF_GRID_BONUS * 100:.0f}% of its current value) to overtake Broome")