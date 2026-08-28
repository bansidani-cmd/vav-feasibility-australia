"""
Australian case regions for vav-feasibility comparison.
Sources: BOM National Water Account 2024 (Gnangara), Water Corporation WA
(Gnangara long-term decline), MDBA alluvial aquifer summary (Nov 2021),
Amusing Planet / geomaps.com.au (Great Artesian Basin), NT.gov.au Darwin
Rural Groundwater (2024), Power and Water Corporation Alice Springs water
supply, Goyder Institute Adelaide Plains groundwater assessment.
"""

REGIONS = {
        "broome_kimberley": {
        "location": "Broome / La Grange, Western Australia",
        "aquifer_type": "unconfined",
        "typical_depth_to_water_m": 10,   # estimate, not directly sourced, flag in writeup
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": False,
        "off_grid": True,
        "terrain": "flat",
        "notes": "Broome Sandstone, monsoonal recharge, good quality under 500mg/L. Second Australian climate analog to Gujarat.",
    },
    "kalgoorlie_goldfields": {
        "location": "Kalgoorlie Goldfields, Western Australia",
        "aquifer_type": "unconfined",
        "typical_depth_to_water_m": 15,   # estimate, palaeochannel and calcrete aquifers typically shallow, not directly sourced
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": True,
        "off_grid": True,
        "terrain": "flat",
        "typical_depth_to_water_m": 15,  # within the real sourced range of 1-40m depending on terrain, playa-lake vs elevated areas; 15m kept as a representative mid-estimate
"notes": "Palaeochannel and calcrete aquifers, hypersaline, up to 5x seawater. Mining region, extreme salinity failure case. Depth sourced from EPA-referenced Kalgoorlie hydrogeological baseline report, real range 1-40m depending on terrain. Kalgoorlie's town water has been piped in via the Goldfields Water Supply Scheme since 1903, specifically because local groundwater was too saline to drink, corroborating the salinity finding independently.",    },
    "gnangara_mound": {
        "location": "Perth, Western Australia",
        "aquifer_type": "unconfined",
        "typical_depth_to_water_m": 8.5,  # real DWER 2019 max DTGW contour data at the anchor point, was previously an estimated 15m regional guess
        "long_term_decline_m": 10,
        "annual_decline_m": 0.5,
        "salinity_issue": False,
        "off_grid": False,
        "notes": "Urban supply aquifer, steady long term decline since 1980. Depth is a real DWER 2019 maximum DTGW contour reading at this specific point, not a regional estimate.",
    },
    "great_artesian_basin": {
        "location": "Western Queensland",
        "aquifer_type": "confined",
        "typical_depth_to_water_m": 500,
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": False,
        "off_grid": True,
        "terrain": "flat",
        "notes": "Pressurised, sealed under an aquitard. Agricultural and pastoral use.",
    },
    "murray_darling_alluvium": {
        "location": "Riverine Plains / Mallee, NSW-VIC",
        "aquifer_type": "unconfined",
        "typical_depth_to_water_m": 20,
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": True,
        "off_grid": False,
        "terrain": "flat",
        "notes": "Naturally saline in places, worsened by land clearing and irrigation.",
        "freshwater_lens_confirmed": True,  # documented near gaining reaches of the River Murray, e.g. Murtho floodplain, Renmark SA
    },
    
    "darwin_top_end": {
        "location": "Darwin rural area, Northern Territory",
        "aquifer_type": "unconfined",
        "typical_depth_to_water_m": 8,
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": False,
        "off_grid": False,
        "terrain": "flat",
        "notes": "Fill and spill system, refills each wet season. Closest Australian climate analog to Gujarat's monsoon cycle.",
    },
    "alice_springs_mereenie": {
        "location": "Alice Springs, Northern Territory",
        "aquifer_type": "confined",
        "typical_depth_to_water_m": 185,
        "long_term_decline_m": None,
        "annual_decline_m": 0.6,
        "salinity_issue": False,
        "off_grid": True,
        "terrain": "flat",
        "notes": "Ancient palaeo-water, little modern recharge, community scale supply.",
    },
    "adelaide_plains": {
        "location": "Adelaide Plains, South Australia",
        "aquifer_type": "unconfined",
        "typical_depth_to_water_m": 10,
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": True,
        "off_grid": False,
        "terrain": "flat",
        "notes": "Shallow coastal aquifer, salinity driven by seawater intrusion from pumping, not naturally saline.",
        "freshwater_lens_confirmed": True,  # documented LeFevre Peninsula, shallow dune recharge over saline deeper water
    },

        "adelaide_hills": {
        "location": "Adelaide Hills, South Australia",
        "aquifer_type": "fractured rock",
        "typical_depth_to_water_m": None,  # regional fractured rock aquifer confirmed at 90-168m, too deep for a surangam. Shallow perched water table depth not confirmed, this is the open question
        "long_term_decline_m": None,
        "annual_decline_m": None,
        "salinity_issue": False,
        "off_grid": False,
        "freshwater_lens_confirmed": False,
        "terrain": "hilly",
        "notes": "Hilly, weathered fractured rock, structurally the closest Australian terrain to Kerala's laterite hills. Surangam candidate, but shallow perched water table depth is unconfirmed, needs local data before scoring.",
    },

}