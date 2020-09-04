from .shared import validate_dates, validate_list_dates


def validate_cycle_dates(cycle: dict):
    return validate_dates(cycle) or {
        'level': 'error',
        'dataPath': '.endDate',
        'message': 'must be greater than startDate'
    }


def validate_cycle(cycle: dict):
    return [
        validate_cycle_dates(cycle),
        validate_list_dates(cycle, 'emissions'),
        validate_list_dates(cycle, 'practices')
    ]
