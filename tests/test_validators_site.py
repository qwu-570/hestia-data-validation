import unittest
import json

from .utils import fixtures_path
from hestia_earth.validators.site import validate_site, validate_soilTexture, validate_depths, validate_site_dates, \
    validate_measurements_dates


class TestValidatorsSite(unittest.TestCase):
    def test_validate_valid(self):
        with open(f"{fixtures_path}/site/valid.json") as f:
            site = json.load(f)
        self.assertListEqual(validate_site(site), [True, True, True, True])

    def test_validate_soilTexture_invalid(self):
        # 90% on same depthUpper / depthLower
        with open(f"{fixtures_path}/site/soilTexture/low-value.json") as f:
            site = json.load(f)
        self.assertEqual(validate_soilTexture(site['measurements']), {
            'level': 'error',
            'dataPath': '.measurements',
            'message': 'The sum of Sand, Silt, and Clay content should equal 100% for each soil depth interval.'
        })

        # remove all depthUpper / depthLower
        with open(f"{fixtures_path}/site/soilTexture/no-depth-high-value.json") as f:
            site = json.load(f)
        self.assertEqual(validate_soilTexture(site['measurements']), {
            'level': 'error',
            'dataPath': '.measurements',
            'message': 'The sum of Sand, Silt, and Clay content should equal 100% for each soil depth interval.'
        })

    def test_validate_soilTexture_valid(self):
        # missing element same depthUpper / depthLower
        with open(f"{fixtures_path}/site/soilTexture/missing-soil.json") as f:
            site = json.load(f)
        self.assertEqual(validate_soilTexture(site['measurements']), True)

        # simple no depth
        with open(f"{fixtures_path}/site/soilTexture/no-depth-valid.json") as f:
            site = json.load(f)
        self.assertEqual(validate_soilTexture(site['measurements']), True)

    def test_validate_depths_valid(self):
        with open(f"{fixtures_path}/site/depths/valid.json") as f:
            site = json.load(f)
        self.assertEqual(validate_depths(site['measurements']), True)

    def test_validate_depths_invalid(self):
        with open(f"{fixtures_path}/site/depths/invalid.json") as f:
            site = json.load(f)
        self.assertEqual(validate_depths(site['measurements']), {
            'level': 'error',
            'dataPath': '.measurements[1].depthLower',
            'message': 'must be greater than depthUpper'
        })

    def test_validate_site_dates_valid(self):
        site = {
            'startDate': '2020-01-01',
            'endDate': '2020-01-02'
        }
        self.assertEqual(validate_site_dates(site), True)

    def test_validate_site_dates_invalid(self):
        site = {
            'startDate': '2020-01-02',
            'endDate': '2020-01-01'
        }
        self.assertEqual(validate_site_dates(site), {
            'level': 'error',
            'dataPath': '.endDate',
            'message': 'must be greater than startDate'
        })

    def test_validate_emissions_dates_valid(self):
        with open(f"{fixtures_path}/site/valid.json") as f:
            cycle = json.load(f)
        self.assertEqual(validate_measurements_dates(cycle['measurements']), True)

    def test_validate_emissions_dates_invalid(self):
        with open(f"{fixtures_path}/site/dates/invalid-measurements.json") as f:
            cycle = json.load(f)
        self.assertEqual(validate_measurements_dates(cycle['measurements']), {
            'level': 'error',
            'dataPath': '.measurements[0].endDate',
            'message': 'must be greater than startDate'
        })


if __name__ == '__main__':
    unittest.main()
