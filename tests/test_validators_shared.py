import unittest

from hestia_earth.validators.shared import validate_dates


class TestValidatorsShared(unittest.TestCase):
    def test_validate_dates(self):
        self.assertEqual(validate_dates({
          'startDate': '2020-01-01'
        }), True)

        self.assertEqual(validate_dates({
          'endDate': '2020-01-02'
        }), True)

        self.assertEqual(validate_dates({
          'startDate': '2020-01-01',
          'endDate': '2020-01-02'
        }), True)

        self.assertEqual(validate_dates({
          'startDate': '2020-01-02',
          'endDate': '2020-01-01'
        }), False)


if __name__ == '__main__':
    unittest.main()
