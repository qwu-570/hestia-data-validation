import unittest

from hestia_earth.validators.site import validate_site


class TestValidatorsSite(unittest.TestCase):
    def test_validate_measurements(self):
        node = {
            'measurements': [{
                '@type': 'Measurement',
                'term': {
                    '@id': 'sandContent',
                    '@type': 'Term',
                    'name': 'Sand content'
                },
                'value': 30
            }, {
                '@type': 'Measurement',
                'term': {
                    '@id': 'siltContent',
                    '@type': 'Term',
                    'name': 'Silt content'
                },
                'value': 30
            }, {
                '@type': 'Measurement',
                'term': {
                    '@id': 'clayContent',
                    '@type': 'Term',
                    'name': 'Clay content'
                },
                'value': 30
            }]
        }
        self.assertListEqual(validate_site(node), [{
            'key': 'measurements',
            'message': 'Sum of Sand, Silt, Clay should equal to 100%'
        }])

        # 100% - valid
        node['measurements'][1]['value'] = 40
        # no errors
        self.assertListEqual(validate_site(node), [])

        # missing element - valid
        node['measurements'].pop()
        self.assertListEqual(validate_site(node), [])


if __name__ == '__main__':
    unittest.main()
