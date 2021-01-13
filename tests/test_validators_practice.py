import unittest

from hestia_earth.validation.validators.practice import validate_cropResidueManagement


class TestValidatorsPractice(unittest.TestCase):
    def test_validate_cropResidueManagement_valid(self):
        products = [{
            'value': 10,
            'term': {
                'termType': 'cropResidueManagement'
            }
        }, {
            'value': 80,
            'term': {
                'termType': 'cropResidueManagement'
            }
        }]
        self.assertEqual(validate_cropResidueManagement(products), True)

    def test_validate_cropResidueManagement_invalid(self):
        products = [{
            'value': 10,
            'term': {
                'termType': 'cropResidueManagement'
            }
        }, {
            'value': 90,
            'term': {
                'termType': 'cropResidueManagement'
            }
        }, {
            'value': 10,
            'term': {
                'termType': 'cropResidueManagement'
            }
        }]
        self.assertEqual(validate_cropResidueManagement(products), {
            'level': 'error',
            'dataPath': '.practices',
            'message': 'value should sum to 100 or less across crop residue management practices',
            'params': {
                'sum': 110
            }
        })
