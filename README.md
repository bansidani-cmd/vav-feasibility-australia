# Vav Feasibility Australia

Could traditional Indian water-access engineering work in Australia? This project takes four traditional systems (the stepwell or *vav*, the *virda*, the *surangam* and the *tanka*) and tests where, and whether, each one is feasible across nine Australian groundwater regions. It combines a transparent scoring model, an economics model with uncertainty propagation, a physics-based freshwater lens calculator, and an interactive map, and then stress-tests its own conclusions.

The aim is an honest feasibility study, not a sales pitch for the vav. Several of the checks below deliberately probe where the model is weak.

## The four technologies

| System | What it is | Where it comes from |
| --- | --- | --- |
| **Vav (stepwell)** | Deep stepped shaft that reaches groundwater as the water table drops | Gujarat and Rajasthan. Rani ki Vav reaches about 28 m |
| **Virda** | Shallow well that skims a freshwater lens floating on denser saline groundwater | Banni grassland, Kutch |
| **Surangam** | Horizontal tunnel into a hillside that intercepts a perched water table by gravity, with no pump | Kerala and Karnataka |
| **Tanka** | Sealed underground cistern fed by roof or catchment runoff | Thar Desert, Rajasthan |

The project also compares the vav with Aboriginal Australian soak wells, an independent local solution to the same problem. A typical soak well is about 1.5 m deep (up to 7 m recorded), against 28 m for Rani ki Vav, roughly 4 times deeper.

## Key results

**Where each technology applies (9 regions):**

- **Vav:** applicable only in unconfined aquifers with water shallower than 35 m. That leaves 6 regions. Western Queensland (Great Artesian Basin, about 500 m, confined) and Alice Springs (about 185 m, confined) are ruled out, and the Adelaide Hills is fractured rock.
- **Virda:** applicable where a freshwater lens over saline water is documented, which here means the Riverine Plains and Mallee, and the Adelaide Plains.
- **Surangam:** applicable in the hilly Adelaide Hills, but a shallow perched water table is unconfirmed there, so it stays a candidate rather than a result.
- **Tanka:** applicable everywhere, since it needs only a catchment surface and every region exceeds the roughly 100 mm annual rainfall the system is known to work on.

**Vav suitability score (0 to 100):**

| Region | Score |
| --- | --- |
| Broome / La Grange, WA | 65.7 |
| Darwin rural area, NT | 53.6 |
| Perth (Gnangara Mound), WA | 37.9 |
| Kalgoorlie Goldfields, WA | 13.6 |
| Adelaide Plains, SA | 5.7 |
| Riverine Plains / Mallee, NSW-VIC | 0 |

**Economics (50,000 L/day, 20-year horizon):**

- The vav has no energy cost but a large up-front excavation cost. Simple payback against a bore is 67 to 77 years across the six regions.
- Monte Carlo propagation (10,000 trials over ranges for pump efficiency, electricity price, bore drilling rate and excavation rate) gives median payback of 49 to 58 years, with a 5th to 95th percentile spread of roughly 21 to 103 years.
- Lifecycle cost per cubic metre over 20 years comes out higher for the vav ($0.046 to $0.116/m3) than for a bore ($0.023 to $0.044/m3). Sourced managed aquifer recharge schemes run $0.04 to $0.36/m3.
- A surangam-style tunnel built with modern horizontal directional drilling costs about $200 to $400 per metre, so $6,000 to $12,000 for a 30 m tunnel, gravity fed with no ongoing energy cost.

In this model, the vav does not beat a bore on cost. Any case for it would rest on other grounds, such as independence from electricity, off-grid resilience or cultural and heritage value.

## Stress-testing the model

| Check | Script | Finding |
| --- | --- | --- |
| Weight sensitivity | `weight_sensitivity.py` | Over 5,000 trials with all four weights perturbed by up to 50%, Broome ranks first in 100% of trials |
| Exact breakeven | `breakeven.py` | That 100% is structural, not luck. Darwin's depth edge is worth only 2.86 points against an off-grid bonus of 15, so the bonus would need to fall below 2.86 for Darwin to win |
| Naive baseline | `baseline_comparison.py` | Picking the shallowest region alone gives Darwin, so the weighted model does change the answer |
| Reachability threshold | `threshold_sensitivity.py` | The same 6 regions are reachable at every threshold from 20 m to 50 m, so the 35 m choice is not driving the result |
| Interpolation accuracy | `cross_validate.py` | Leave-one-out error on the map surface is 17.6 points on average (maximum 42.2), which is large |
| Interpolation power | `idw_power_sensitivity.py` | Error keeps falling as the IDW exponent rises (19.2 at power 1 down to 9.7 at 20), a sign of how weakly 9 anchors constrain the surface |
| Anchor spacing | `anchor_distances.py` | The closest pair is 33 km apart (Adelaide Plains and Hills), the next 355 km, so most of the map is far from any anchor |

## Freshwater lens model

`lens_model.py` implements the Ghyben-Herzberg relation from first principles: `d = z * rho_f / (rho_s - rho_f)`, with saline density estimated from total dissolved solids. The recharge mound height `z` is deliberately left as an open parameter because no regional value has been sourced. It is a calculator to interrogate, not a prediction.

## Interactive map

`viewer/map.html` is a Leaflet map showing the nine regions, their technology applicability and scores, and a heat surface interpolated across mainland Australia by inverse-distance weighting, clipped to a hand-traced coastline. The surface is illustrative only, for the reasons in the table above.

## Project layout

| Path | Purpose |
| --- | --- |
| `data/au_regions.py` | The 9 Australian regions with aquifer type, depth, salinity, off-grid status and notes |
| `data/rajasthan_kutch.py`, `data/surangam.py`, `data/soak_wells.py` | Traditional system parameters and the soak well comparison |
| `sim/score.py` | Scores all four technologies per region and exports map data |
| `sim/lifecycle_cost.py`, `sim/monte_carlo.py`, `sim/surangam_cost_au.py` | Economics and uncertainty |
| `sim/lens_model.py` | Freshwater lens physics |
| `sim/interpolate.py` | IDW surface and coastline filter |
| `sim/*_sensitivity.py`, `breakeven.py`, `baseline_comparison.py`, `cross_validate.py`, `anchor_distances.py` | Robustness checks |
| `sim/wa_bore_query.py`, `sim/gnangara_dtgw_query.py` | Queries to Western Australian government groundwater services for real depth data |
| `sim/test_core.py` | 10 unit tests |
| `viewer/` | Interactive map and generated data |

## Run it

```bash
python sim/score.py               # scores regions, writes viewer/regions.json
python sim/interpolate.py         # builds viewer/surface.json
python sim/lifecycle_cost.py
python sim/monte_carlo.py
python sim/weight_sensitivity.py
python -m unittest sim.test_core -v

cd viewer
python -m http.server 8000        # then open http://localhost:8000/map.html
```

The analysis scripts use only the Python standard library. The two `*_query.py` scripts need `requests` and network access.

## Limitations

- Several depths to water are estimates rather than measurements. Broome (10 m) and Kalgoorlie (15 m, within a sourced range of 1 to 40 m) are flagged as such in the code. Perth uses a real 2019 Western Australian government maximum depth-to-groundwater contour at the anchor point.
- The scoring weights were chosen by judgement, not derived, which is why the sensitivity analysis exists.
- Nine anchor regions cannot support a continuous map. The heat surface between anchors is weakly constrained and should not be read as a prediction.
- Virda and surangam applicability depends on local hydrogeology that is documented for some regions and unconfirmed for others.
- Cost inputs come from published ranges and contractor pricing, and traditional Indian labour rates do not transfer to Australia.
- The coastline used to clip the map is a simplified hand-traced outline, not a survey boundary.

## Sources

BOM National Water Account 2024, Water Corporation WA, the Murray-Darling Basin Authority, NT Government and Power and Water Corporation, the Goyder Institute, Western Australian government spatial data services, India Water Portal, CSE India, Down To Earth, and Moggridge's work on Aboriginal people and groundwater.
