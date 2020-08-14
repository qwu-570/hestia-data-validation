import unittest
import json

from .utils import fixtures_path
from hestia_earth.validators.site import validate_site


class TestValidatorsSite(unittest.TestCase):
    def test_validate_valid(self):
        with open(f"{fixtures_path}/site/valid.jsonld") as jsonld_file:
            site = json.load(jsonld_file)
        self.assertListEqual(validate_site(site), [True])

    def test_validate_soilTexture_invalid(self):
        # 90% on same depthUpper / depthLower
        with open(f"{fixtures_path}/site/soilTexture/low-value.jsonld") as jsonld_file:
            site = json.load(jsonld_file)
        self.assertListEqual(validate_site(site), [{
            'level': 'error',
            'dataPath': '.measurements',
            'message': 'The sum of Sand, Silt, and Clay content should equal 100% for each soil depth interval.'
        }])

        # remove all depthUpper / depthLower
        with open(f"{fixtures_path}/site/soilTexture/no-depth-high-value.jsonld") as jsonld_file:
            site = json.load(jsonld_file)
        self.assertListEqual(validate_site(site), [{
            'level': 'error',
            'dataPath': '.measurements',
            'message': 'The sum of Sand, Silt, and Clay content should equal 100% for each soil depth interval.'
        }])

    def test_validate_soilTexture_valid(self):
        # missing element same depthUpper / depthLower
        with open(f"{fixtures_path}/site/soilTexture/missing-soil.jsonld") as jsonld_file:
            site = json.load(jsonld_file)
        self.assertListEqual(validate_site(site), [True])

        # simple no depth
        with open(f"{fixtures_path}/site/soilTexture/no-depth-valid.jsonld") as jsonld_file:
            site = json.load(jsonld_file)
        self.assertListEqual(validate_site(site), [True])


if __name__ == '__main__':
    unittest.main()
