"""
Rajasthan and Kutch traditional water systems. Both from genuinely
arid, low-rainfall regions, a better climate analog for parts of
Australia than Gujarat's monsoon plains.

Source: Wikipedia (Taanka), Down To Earth, ResearchGate (Banni
grassland virda studies).
"""

TANKA = {
    "type": "sealed underground cistern, collects rooftop or catchment runoff, not groundwater",
    "typical_capacity_l": (1000, 500000),
    "key_advantage": "sealed and underground, so evaporation loss is minimal, unlike an open vav shaft",
    "aquifer_dependent": False,   # works anywhere with a catchment surface, no geology filter needed
    "region": "Thar Desert, western Rajasthan",
}

VIRDA = {
    "type": "shallow well exploiting a freshwater lens floating on denser saline groundwater",
    "typical_depth_m": 3.3,
    "mechanism": "rainwater infiltrates and sits above saline groundwater due to density difference, with a brackish transition zone between",
    "key_advantage": "accesses fresh water in naturally saline aquifer settings, without needing desalination",
    "caveat": "requires the same fresh-over-saline density stratification found in Kutch. Not confirmed for any Australian region, would need local hydrogeological data to test",
    "region": "Banni grassland, Kutch, Gujarat",
}