"""
Ghyben-Herzberg freshwater lens model. This is the physics underneath
the virda mechanism, computed from first principles rather than cited
from literature.

Derivation: hydrostatic balance between a freshwater column and the
saline water it floats on, at the interface:
    rho_f * (z + d) = rho_s * d
    d = z * rho_f / (rho_s - rho_f)

rho_f = 1000 kg/m3.
rho_s estimated from local salinity via rho ~= 1000 + 0.696 * TDS(g/L),
a standard approximation for brackish to saline groundwater (not
accurate for true brines above roughly 150g/L).

z, the recharge mound height above the reference datum, is NOT sourced
for any region here. It is the open, adjustable parameter. This is a
calculator you can interrogate, not a claimed prediction, until a real
site-specific z is found.
"""

RHO_FRESH = 1000

def salinity_to_density(tds_mg_l):
    return RHO_FRESH + 0.696 * (tds_mg_l / 1000)

def lens_interface_depth(z_m, tds_mg_l):
    rho_s = salinity_to_density(tds_mg_l)
    return z_m * RHO_FRESH / (rho_s - RHO_FRESH)

# Salinity anchors, both from sources already cited earlier in this project
REGIONS_TDS_MG_L = {
    "adelaide_plains_lefevre": 21000,     # documented deeper Q1 salinity, LeFevre Peninsula
    "murray_darling_upper_bound": 320000, # upper bound from evapoconcentrated groundwater, not a typical basin-wide figure

}
def calibrate_mound_height(observed_lens_thickness_m, tds_mg_l):
    """
    Back-solve the recharge mound height implied by a real observed
    lens thickness, instead of guessing z. Inverts the same relation:
    d = z * rho_f / (rho_s - rho_f)  =>  z = d * (rho_s - rho_f) / rho_f
    """
    rho_s = salinity_to_density(tds_mg_l)
    return observed_lens_thickness_m * (rho_s - RHO_FRESH) / RHO_FRESH

if __name__ == "__main__":
    # Sanity check: LeFevre Peninsula's real fresh lens is documented at
    # roughly 2m average thickness. Calibrate against that instead of
    # guessing a mound height.
    observed_thickness_m = 2.0
    calibrated_z = calibrate_mound_height(observed_thickness_m, REGIONS_TDS_MG_L["adelaide_plains_lefevre"])
    print(f"Calibrated recharge mound height from real LeFevre data: {calibrated_z:.3f}m")

    for name, tds in REGIONS_TDS_MG_L.items():
        d = lens_interface_depth(calibrated_z, tds)
        print(f"  {name} at calibrated z: interface at {d:.2f}m, usable fresh column roughly {calibrated_z + d:.2f}m")