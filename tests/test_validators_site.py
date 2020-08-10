import unittest
import json
import copy

from .utils import fixtures_path
from hestia_earth.validators.site import validate_site


class TestValidatorsSite(unittest.TestCase):
    def test_validate_valid(self):
        with open(f"{fixtures_path}/valid/site.jsonld") as jsonld_file:
            site = json.load(jsonld_file)

        self.assertListEqual(validate_site(site), [True])

    def test_validate_measurements_invalid(self):
        with open(f"{fixtures_path}/valid/site.jsonld") as jsonld_file:
            site = json.load(jsonld_file)

        # 90% on same depthUpper / depthLower
        site['measurements'][0]['value'] = 30
        self.assertListEqual(validate_site(site), [{
            'key': 'measurements',
            'message': 'Sum of Sand, Silt, Clay should equal to 100%'
        }])

    def test_validate_measurements_valid(self):
        with open(f"{fixtures_path}/valid/site.jsonld") as jsonld_file:
            site = json.load(jsonld_file)

        # missing element same depthUpper / depthLower
        site_copy = copy.deepcopy(site)
        del site_copy['measurements'][0]
        self.assertListEqual(validate_site(site_copy), [True])

        # remove all depthUpper / depthLower
        site_copy = copy.deepcopy(site)
        for measurement in site_copy['measurements']:
            del measurement['depthUpper']
            del measurement['depthLower']
        del site_copy['measurements'][2:]
        self.assertListEqual(validate_site(site_copy), [True])


if __name__ == '__main__':
    unittest.main()
