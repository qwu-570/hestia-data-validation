import unittest

from hestia_earth.validation.utils import _diff_in_years, _is_in_days, _list_has_props


class TestUtils(unittest.TestCase):
    def test_diff_in_years(self):
        self.assertEqual(_diff_in_years('1990-01-01', '1999-02-01'), 9.1)

    def test_is_in_days(self):
        self.assertTrue(_is_in_days('2000-01-01'))
        self.assertFalse(_is_in_days('2000'))

    def test_list_has_props(self):
        value1 = {'id': 1}
        value2 = {'type': 'type'}
        values = [value1, value2]
        self.assertListEqual(list(_list_has_props(values, ['id'])), [value1])
