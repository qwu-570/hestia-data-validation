import unittest

from hestia_earth.validation import validate


class TestValidation(unittest.TestCase):
    def test_validate_true(self):
        self.assertEqual(validate([{'@type': 'Site'}]), [True])


if __name__ == '__main__':
    unittest.main()
