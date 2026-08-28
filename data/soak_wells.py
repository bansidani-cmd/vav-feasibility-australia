"""
Aboriginal Australian soak wells (also called native wells or soakages).
A genuinely independent, pre-existing Australian parallel to the vav:
same underlying idea (dig down to reach groundwater), same problem
(seasonal or unreliable surface water), completely different scale.

Source: Moggridge, "Aboriginal People and Groundwater," Royal Society
of Queensland Proceedings; Bayly survey cited therein.
"""

SOAK_WELLS = {
    "typical_depth_m": 1.5,
    "max_recorded_depth_m": 7,
    "method": "Hand dug into sand or permeable sediment at known soakage sites, often near ephemeral riverbeds, sand hills, or salt lakes.",
    "maintenance": "Filled with debris, sticks or sand between uses, or capped, to reduce evaporation and contamination.",
    "knowledge_system": "Location was specialised traditional knowledge, passed down and often not shared outside the community.",
}

# For direct comparison. Same basic idea, three orders of magnitude
# apart in scale and investment.
COMPARISON = {
    "rani_ki_vav": {"max_depth_m": 28, "construction": "Multi-decade monumental masonry project, royal patronage, 11th century."},
    "soak_well": {"max_depth_m": 7, "construction": "Hand dug by individuals or small groups, using minimal tools, as needed."},
}