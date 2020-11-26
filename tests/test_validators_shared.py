import unittest

from hestia_earth.validation.validators.data.lookups import import_lookup_table, get_table_value
from hestia_earth.validation.validators.shared import validate_dates, validate_list_dates, diff_in_years, \
    list_has_props, validate_list_duplicated, validate_node_children_termType, validate_list_min_max, \
    validate_country, validate_region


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

    def test_validate_emissions_dates_valid(self):
        node = {
            'list': [{
                'startDate': '2020-01-01',
                'endDate': '2020-01-02'
            }]
        }
        self.assertEqual(validate_list_dates(node, 'list'), True)

    def test_validate_emissions_dates_invalid(self):
        node = {
            'list': [{
                'startDate': '2020-01-02',
                'endDate': '2020-01-01'
            }]
        }
        self.assertEqual(validate_list_dates(node, 'list'), {
            'level': 'error',
            'dataPath': '.list[0].endDate',
            'message': 'must be greater than startDate'
        })

    def test_validate_list_duplicated_valid(self):
        node = {
            'list': [{
                'startDate': '2020-01-01',
                'endDate': '2020-01-02',
                'value': '1'
            }, {
                'startDate': '2020-01-01',
                'endDate': '2020-01-03',
                'value': '2'
            }]
        }
        self.assertEqual(validate_list_duplicated(node, 'list', ['startDate', 'endDate']), True)

    def test_validate_list_duplicated_invalid(self):
        node = {
            'list': [{
                'startDate': '2020-01-01',
                'endDate': '2020-01-02',
                'value': '1'
            }, {
                'startDate': '2020-01-01',
                'endDate': '2020-01-02',
                'value': '2'
            }]
        }
        self.assertEqual(validate_list_duplicated(node, 'list', ['startDate', 'endDate']), {
            'level': 'error',
            'dataPath': '.list[0]',
            'message': 'Duplicates found. '
            'Please make sure there is only one entry with the same startDate, endDate'
        })

    def test_diff_in_years(self):
        self.assertEqual(diff_in_years('1990-01-01', '1999-02-01'), 9.1)

    def test_list_has_props(self):
        value1 = {'id': 1}
        value2 = {'type': 'type'}
        values = [value1, value2]
        self.assertListEqual(list(list_has_props(values, ['id'])), [value1])

    def test_validate_node_children_termType_valid(self):
        node = {
            'type': 'Site',
            'country': {
                'type': 'Term',
                'termType': 'region'
            }
        }
        self.assertEqual(validate_node_children_termType(node), [True])
        node = {
            'type': 'Site',
            'prop-without-restriction': {
                'type': 'Term',
                'termType': 'random type'
            }
        }
        self.assertEqual(validate_node_children_termType(node), [True])
        node = {
            'type': 'Emission',
            'inputs': [{
                'type': 'Term',
                'termType': 'electricity'
            }]
        }
        self.assertEqual(validate_node_children_termType(node), [True])

    def test_validate_node_children_termType_invalid(self):
        node = {
            'type': 'Site',
            'country': {
                'type': 'Term',
                'termType': 'model'
            }
        }
        self.assertEqual(validate_node_children_termType(node), [{
            'level': 'error',
            'dataPath': '.country.termType',
            'message': 'invalid termType',
            'params': {
                'termType': ['region']
            }
        }])
        node = {
            'type': 'Emission',
            'inputs': [{
                'type': 'Term',
                'termType': 'model'
            }]
        }
        lookups = import_lookup_table('property-to-termType.csv')
        values = get_table_value(lookups, 'schemaproperty', 'Emission.inputs', 'termtype')[0].split(';')
        self.assertEqual(validate_node_children_termType(node), [{
            'level': 'error',
            'dataPath': '.inputs[0].termType',
            'message': 'invalid termType',
            'params': {
                'termType': values
            }
        }])

    def test_validate_list_min_max_valid(self):
        node = {
            'list': [{
                'min': 10,
                'max': 100
            }]
        }
        self.assertEqual(validate_list_min_max(node, 'list'), True)

    def test_validate_list_min_max_invalid(self):
        node = {
            'list': [{
                'min': 100,
                'max': 10
            }]
        }
        self.assertEqual(validate_list_min_max(node, 'list'), {
            'level': 'error',
            'dataPath': '.list[0].max',
            'message': 'must be greater than min'
        })

    def test_validate_country_valid(self):
        node = {
            'country': {
                '@id': 'GADM-AUS',
                'name': 'Australia'
            }
        }
        self.assertEqual(validate_country(node), True)

    def test_validate_country_invalid(self):
        node = {
            'country': {
                '@id': 'region-world',
                'name': 'World'
            }
        }
        self.assertEqual(validate_country(node), {
            'level': 'error',
            'dataPath': '.country',
            'message': 'must be a country'
        })

    def test_validate_region_valid(self):
        node = {
            'country': {
                '@id': 'GADM-AUS',
                'name': 'Australia'
            },
            'region': {
                '@id': 'GADM-AUS.1_1'
            }
        }
        self.assertEqual(validate_region(node), True)

    def test_validate_region_invalid(self):
        node = {
            'country': {
                '@id': 'GADM-AUS',
                'name': 'Australia'
            },
            'region': {
                '@id': 'GADM-FRA.1_1'
            }
        }
        self.assertEqual(validate_region(node), {
            'level': 'error',
            'dataPath': '.region',
            'message': 'must be within the country',
            'params': {
                'country': 'Australia'
            }
        })


if __name__ == '__main__':
    unittest.main()
