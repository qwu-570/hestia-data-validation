import unittest
import json

from .utils import fixtures_path
from hestia_earth.validators.site import validate_site


class TestValidatorsSite(unittest.TestCase):
    def test_validate_measurements(self):
        with open(f"{fixtures_path}/valid/site.jsonld") as jsonld_file:
            site = json.load(jsonld_file)

        # no errors
        self.assertListEqual(validate_site(site), [True])

        # 90% - errors
        site['measurements'][0]['value'] = 30
        self.assertListEqual(validate_site(site), [{
            'key': 'measurements',
            'message': 'Sum of Sand, Silt, Clay should equal to 100%'
        }])

        # missing element - valid
        site['measurements'].pop()
        self.assertListEqual(validate_site(site), [True])


if __name__ == '__main__':
    unittest.main()
