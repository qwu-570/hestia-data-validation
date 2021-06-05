from hestia_earth.utils.tools import list_sum
from hestia_earth.validation.utils import _filter_list_errors, run_model_from_node
from .shared import value_difference


def validate_emissions_model(node: dict):
    emissions = node.get('emissions', [])
    return _filter_list_errors(map(_validate_emission_model(node), enumerate(emissions)))


def _validate_emission_model(node: dict):
    def validate(emission_indexed: tuple):
        index = emission_indexed[0]
        emission = emission_indexed[1]
        try:
            value = list_sum(emission.get('value', []))
            expected = run_model_from_node(emission, node)
            print(expected)
            expected_value = list_sum(
                expected[0].get('value', []) if isinstance(expected, list) else expected.get('value', [])
            )
            delta = value_difference(value, expected_value)
            return delta < 0.05 or {
                'level': 'error',
                'dataPath': f".emissions[{index}].value",
                'message': 'the value provided is not consistent with the model result',
                'params': {
                    'model': emission.get('methodModel', {}),
                    'term': emission.get('term', {}),
                    'current': value,
                    'expected': expected_value,
                    'delta': delta * 100
                }
            }
        except ModuleNotFoundError:
            return True
    return validate
