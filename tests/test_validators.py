import unittest
from unittest.mock import patch
import json

from .utils import fixtures_path
from hestia_earth.validators import validate_node


class TestValidators(unittest.TestCase):
    @patch('hestia_earth.validators.validate_site')
    def test_validate_node_type_validation(self, mock_validate_site):
        node = {'type': 'Site'}
        validate_node(node)
        mock_validate_site.assert_called_once_with(node)

    def test_validate_node_no_validation(self):
        node = {'@type': 'Actor'}
        self.assertEqual(validate_node(node), [])

    @patch('hestia_earth.validators.validate_site')
    def test_validate_nested(self, mock_validate_site):
        with open(f"{fixtures_path}/nested.json") as jsonld_file:
            node = json.load(jsonld_file)
        self.assertEqual(validate_node(node), [])
        mock_validate_site.assert_called_once()


if __name__ == '__main__':
    unittest.main()
