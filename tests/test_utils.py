import unittest

from hestia_earth.validation.utils import _list_has_props


class TestUtils(unittest.TestCase):
    def test_list_has_props(self):
        value1 = {'id': 1}
        value2 = {'type': 'type'}
        values = [value1, value2]
        self.assertListEqual(list(_list_has_props(values, ['id'])), [value1])
