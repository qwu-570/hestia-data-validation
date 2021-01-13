import unittest

from hestia_earth.validation.utils import _diff_in_years, _list_has_props


class TestValidatorsShared(unittest.TestCase):
    def test_diff_in_years(self):
        self.assertEqual(_diff_in_years('1990-01-01', '1999-02-01'), 9.1)

    def test_list_has_props(self):
        value1 = {'id': 1}
        value2 = {'type': 'type'}
        values = [value1, value2]
        self.assertListEqual(list(_list_has_props(values, ['id'])), [value1])
