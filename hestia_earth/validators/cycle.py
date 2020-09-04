from typing import List

from .shared import validate_dates


def validate_emissions_dates(emissions: List[dict]):
    def validate(values):
        emission = values[1]
        index = values[0]
        return validate_dates(emission) or {
            'level': 'error',
            'dataPath': f".emissions[{index}].endDate",
            'message': 'must be greater than startDate'
        }

    results = list(map(validate, enumerate(emissions)))
    return next((x for x in results if x is not True), True)


def validate_cycle_dates(cycle: dict):
    return validate_dates(cycle) or {
        'level': 'error',
        'dataPath': '.endDate',
        'message': 'must be greater than startDate'
    }


def validate_cycle(cycle: dict):
    return [
        validate_cycle_dates(cycle),
        validate_emissions_dates(cycle['emissions']) if 'emissions' in cycle else True
    ]
