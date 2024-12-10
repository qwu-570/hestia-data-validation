from hestia_earth.schema import TermTermType
from hestia_earth.utils.tools import flatten

from hestia_earth.validation.utils import _filter_list_errors


def _below_occupation(index: int, value: float, blank_nodes: list, suffix: str):
    other_values = list(filter(lambda b: b.get('term', {}).get('@id').endswith(suffix), blank_nodes))
    other_values = [other_value.get('value', 0) for other_value in other_values]
    return len(other_values) == 0 or all([
        value <= other_value for other_value in other_values
    ]) or {
        'level': 'error',
        'dataPath': f".emissionsResourceUse[{index}].value",
        'message': 'must be less than or equal to land occupation',
        'params': {
            'current': value
        }
    }


def validate_landTransformation(node: dict, list_key='emissionsResourceUse'):
    blank_nodes = node.get(list_key, [])
    land_occupation_blank_nodes = [v for v in blank_nodes if v.get('term', {}).get('@id').startswith('landOccupation')]

    def validate(values: tuple):
        index, blank_node = values
        term_id = blank_node.get('term', {}).get('@id')
        value = blank_node.get('value', 0)
        return not term_id.startswith('landTransformation') or [
            not term_id.endswith('DuringCycle') or
            _below_occupation(index, value, land_occupation_blank_nodes, 'DuringCycle'),
            not term_id.endswith('InputsProduction') or
            _below_occupation(index, value, land_occupation_blank_nodes, 'InputsProduction')
        ]

    return _filter_list_errors(flatten(map(validate, enumerate(blank_nodes))))


def validate_inonising_compounds_waste(node: dict, list_key='emissionsResourceUse'):
    blank_nodes = node.get(list_key, [])

    def validate(values: tuple):
        index, blank_node = values
        term_id = blank_node.get('term', {}).get('@id')
        nb_inputs = len(blank_node.get('inputs', []))
        input_term_types = [i.get('termType') for i in blank_node.get('inputs', [])]
        not_waste_term_types = list(set(filter(lambda t: t != TermTermType.WASTE.value, input_term_types)))
        valid_inputs = len(not_waste_term_types) == 0 and nb_inputs <= 1
        return not term_id.startswith('ionisingCompounds') or valid_inputs or {
            'level': 'error',
            'dataPath': f".{list_key}[{index}].inputs",
            'message': 'must have a single inputs of termType waste',
            'params': {
                'termTypes': not_waste_term_types,
                'inputs': nb_inputs
            }
        }

    return _filter_list_errors(flatten(map(validate, enumerate(blank_nodes))))
