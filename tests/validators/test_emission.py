import json

from tests.utils import fixtures_path
from hestia_earth.validation.validators.emission import validate_emissions_model


def test_validate_emissions_model_valid():
    with open(f"{fixtures_path}/emission/model/valid.json") as f:
        cycle = json.load(f)

    assert validate_emissions_model(cycle) is True


def test_validate_emissions_model_invalid():
    with open(f"{fixtures_path}/emission/model/invalid.json") as f:
        cycle = json.load(f)

    assert validate_emissions_model(cycle) == {
        'level': 'error',
        'dataPath': '.emissions[0].value',
        'message': 'the value provided is not consistent with the model result',
        'params': {
            'model': {
                '@type': 'Term',
                '@id': 'ipcc2019',
                'name': 'IPCC (2019)',
                'termType': 'model'
            },
            'term': {
                '@type': 'Term',
                '@id': 'co2ToAirUreaHydrolysis',
                'name': 'CO2, to air, urea hydrolysis',
                'units': 'kg CO2',
                'termType': 'emission'
            },
            'current': 200,
            'expected': 157.100021417863,
            'delta': 27.310000000000002
        }
    }
