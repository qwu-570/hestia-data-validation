import unittest
from unittest.mock import patch
import json

from .utils import fixtures_path
from hestia_earth.validation.validators import validate_node


class TestValidators(unittest.TestCase):
    @patch('hestia_earth.validation.validators.validate_site')
    def test_validate_node_type_validation(self, mock_validate_site):
        node = {'type': 'Site'}
        validate_node(node)
        mock_validate_site.assert_called_once_with(node)

    def test_validate_node_no_validation(self):
        node = {'@type': 'Actor'}
        self.assertEqual(validate_node(node), [])

    @patch('hestia_earth.validation.validators.validate_cycle')
    @patch('hestia_earth.validation.validators.validate_site')
    def test_validate_nested(self, mock_validate_site, mock_validate_cycle):
        with open(f"{fixtures_path}/cycle/valid.json") as f:
            node = json.load(f)
        self.assertEqual(validate_node(node), [])
        mock_validate_cycle.assert_called_once()
        mock_validate_site.assert_called_once()

    def test_validate_nested_keys(self):
        with open(f"{fixtures_path}/cycle/invalid.json") as f:
            node = json.load(f)
        self.assertEqual(validate_node(node), [{
            'level': 'error',
            'dataPath': '.site.country',
            'message': 'invalid termType',
            'params': {
                'termType': ['region']
            }
        }, {
            'level': 'error',
            'dataPath': '.site.measurements[0].term',
            'message': 'invalid termType',
            'params': {
                'termType': ['measurement', 'soilTexture', 'soilType', 'usdaSoilType']
            }
        }])


if __name__ == '__main__':
    unittest.main()
