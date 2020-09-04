import unittest
import json

from .utils import fixtures_path
from hestia_earth.validators.cycle import validate_cycle, validate_cycle_dates, validate_emissions_dates


class TestValidatorscycle(unittest.TestCase):
    def test_validate_valid(self):
        with open(f"{fixtures_path}/cycle/valid.json") as f:
            cycle = json.load(f)
        self.assertListEqual(validate_cycle(cycle), [True, True])

    def test_validate_cycle_dates_valid(self):
        cycle = {
            'startDate': '2020-01-01',
            'endDate': '2020-01-02'
        }
        self.assertEqual(validate_cycle_dates(cycle), True)

    def test_validate_cycle_dates_invalid(self):
        cycle = {
            'startDate': '2020-01-02',
            'endDate': '2020-01-01'
        }
        self.assertEqual(validate_cycle_dates(cycle), {
            'level': 'error',
            'dataPath': '.endDate',
            'message': 'must be greater than startDate'
        })

    def test_validate_emissions_dates_valid(self):
        with open(f"{fixtures_path}/cycle/valid.json") as f:
            cycle = json.load(f)
        self.assertEqual(validate_emissions_dates(cycle['emissions']), True)

    def test_validate_emissions_dates_invalid(self):
        with open(f"{fixtures_path}/cycle/dates/invalid-emissions.json") as f:
            cycle = json.load(f)
        self.assertEqual(validate_emissions_dates(cycle['emissions']), {
            'level': 'error',
            'dataPath': '.emissions[0].endDate',
            'message': 'must be greater than startDate'
        })


if __name__ == '__main__':
    unittest.main()
