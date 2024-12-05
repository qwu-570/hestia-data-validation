import os
import json

from tests.utils import fixtures_path
from hestia_earth.validation.validators.indicator import (
    validate_landTransformation,
    validate_inonising_compounds_waste
)

class_path = 'hestia_earth.validation.validators.indicator'
fixtures_folder = os.path.join(fixtures_path, 'indicator')


def test_validate_landTransformation_valid():
    # no infrastructure should be valid
    assert validate_landTransformation({}) is True

    with open(f"{fixtures_folder}/landTransformation/valid.json") as f:
        data = json.load(f)
    assert validate_landTransformation({'emissionsResourceUse': data['nodes']}, 'emissionsResourceUse') is True


def test_validate_landTransformation_invalid():
    with open(f"{fixtures_folder}/landTransformation/invalid.json") as f:
        data = json.load(f)
    assert validate_landTransformation({'emissionsResourceUse': data['nodes']}, 'emissionsResourceUse') == {
        'level': 'error',
        'dataPath': '.emissionsResourceUse[1].value',
        'message': 'must be less than or equal to land occupation',
        'params': {
            'current': 0.2
        }
    }


def test_validate_inonising_compounds_waste_valid():
    # no infrastructure should be valid
    assert validate_inonising_compounds_waste({}) is True

    with open(f"{fixtures_folder}/ionisingCompounds/valid.json") as f:
        data = json.load(f)
    assert validate_inonising_compounds_waste({'emissionsResourceUse': data['nodes']}, 'emissionsResourceUse') is True


def test_validate_inonising_compounds_waste_invalid():
    with open(f"{fixtures_folder}/ionisingCompounds/invalid.json") as f:
        data = json.load(f)
    assert validate_inonising_compounds_waste({'emissionsResourceUse': data['nodes']}, 'emissionsResourceUse') == {
        'level': 'error',
        'dataPath': '.emissionsResourceUse[0].inputs',
        'message': 'must have a single inputs of termType waste',
        'params': {
            'termTypes': [],
            'inputs': 2
        }
    }
