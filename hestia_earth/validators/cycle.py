from .shared import validate_dates, validate_list_dates, diff_in_days


def validate_cycle_dates(cycle: dict):
    return validate_dates(cycle) or {
        'level': 'error',
        'dataPath': '.endDate',
        'message': 'must be greater than startDate'
    }


def validate_cycleDuration(cycle: dict):
    duration = diff_in_days(cycle.get('startDate'), cycle.get('endDate'))
    return duration == round(cycle.get('cycleDuration'), 1) or {
        'level': 'error',
        'dataPath': '.cycleDuration',
        'message': f"must equal to endDate - startDate in days (~{duration})"
    }


def validate_cycle(cycle: dict):
    return [
        validate_cycle_dates(cycle),
        validate_cycleDuration(cycle) if 'cycleDuration' in cycle
        and 'startDate' in cycle and 'endDate' in cycle and cycle.get('numberOfCycles') is None else True,
        validate_list_dates(cycle, 'emissions'),
        validate_list_dates(cycle, 'practices')
    ]
