"""
Modern Australian cost for a surangam-style horizontal water intercept.
Traditional Indian hand-excavation labour rates do not transfer, so
this uses small-diameter horizontal directional drilling (HDD), the
closest existing Australian trenchless method, as the real-world stand
in construction technique.

Source: Australian HDD contractor pricing, small diameter conduit
work in normal clay ground, $200-400/m.
"""

HDD_LOW_PER_M = 200
HDD_HIGH_PER_M = 400

def surangam_cost_au(length_m):
    return length_m * HDD_LOW_PER_M, length_m * HDD_HIGH_PER_M

if __name__ == "__main__":
    for length in [15, 30, 60]:
        low, high = surangam_cost_au(length)
        print(f"{length}m suranga-style tunnel: ${low:,.0f} to ${high:,.0f}, zero ongoing energy cost, gravity fed")