"""
Unit tests for the pure, deterministic logic in this project. Run with:
python -m unittest sim.test_core -v
"""

import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
sys.path.append(str(Path(__file__).resolve().parent.parent / "data"))

from interpolate import point_in_polygon, AUSTRALIA_OUTLINE
from lens_model import lens_interface_depth, salinity_to_density, RHO_FRESH


class TestPointInPolygon(unittest.TestCase):
    def test_sydney_is_inside(self):
        self.assertTrue(point_in_polygon(-33.87, 151.21, AUSTRALIA_OUTLINE))

    def test_tasman_sea_is_outside(self):
        self.assertFalse(point_in_polygon(-33.87, 160.0, AUSTRALIA_OUTLINE))

    def test_indian_ocean_west_is_outside(self):
        self.assertFalse(point_in_polygon(-25.0, 100.0, AUSTRALIA_OUTLINE))

    def test_alice_springs_is_inside(self):
        self.assertTrue(point_in_polygon(-23.7, 133.88, AUSTRALIA_OUTLINE))


class TestLensModel(unittest.TestCase):
    def test_zero_mound_gives_zero_interface(self):
        self.assertAlmostEqual(lens_interface_depth(0, 21000), 0)

    def test_higher_salinity_gives_shallower_interface(self):
        low_salinity_depth = lens_interface_depth(1.0, 10000)
        high_salinity_depth = lens_interface_depth(1.0, 50000)
        self.assertGreater(low_salinity_depth, high_salinity_depth)

    def test_density_increases_with_salinity(self):
        self.assertGreater(salinity_to_density(30000), salinity_to_density(10000))
        self.assertEqual(salinity_to_density(0), RHO_FRESH)


class TestScoring(unittest.TestCase):
    def test_confined_aquifer_is_never_applicable(self):
        from score import score_vav
        confined_region = {"aquifer_type": "confined", "typical_depth_to_water_m": 5,
                            "salinity_issue": False, "off_grid": False}
        result = score_vav(confined_region)
        self.assertFalse(result["applicable"])

    def test_too_deep_is_never_applicable(self):
        from score import score_vav
        deep_region = {"aquifer_type": "unconfined", "typical_depth_to_water_m": 100,
                        "salinity_issue": False, "off_grid": False}
        result = score_vav(deep_region)
        self.assertFalse(result["applicable"])

    def test_salinity_lowers_score(self):
        from score import score_vav
        clean = {"aquifer_type": "unconfined", "typical_depth_to_water_m": 10,
                  "salinity_issue": False, "off_grid": False}
        saline = {"aquifer_type": "unconfined", "typical_depth_to_water_m": 10,
                   "salinity_issue": True, "off_grid": False}
        self.assertGreater(score_vav(clean)["score"], score_vav(saline)["score"])


if __name__ == "__main__":
    unittest.main()