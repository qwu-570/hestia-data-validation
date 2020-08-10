from typing import List
from functools import reduce


def group_measurements_depth(measurements: List[dict]):
    def group_by(group: dict, measurement: dict):
        key = measurement['depthUpper'] + measurement['depthLower'] \
            if 'depthUpper' in measurement and 'depthLower' in measurement else 'default'
        if key not in group:
            group[key] = []
        group[key].extend([measurement])
        return group

    return reduce(group_by, measurements, {})


def validate_measurements(measurements: List[dict]):
    def validate(values):
        values = list(filter(lambda v: v['term']['@id'] in contents_ids, values))
        return len(values) != len(contents_ids) or 99.5 < sum(map(lambda v: v['value'], values)) < 100.5 or {
            'key': 'measurements',
            'message': 'Sum of Sand, Silt, Clay should equal to 100%'
        }

    contents_ids = ['sandContent', 'siltContent', 'clayContent']
    results = list(map(validate, group_measurements_depth(measurements).values()))
    return next((x for x in results if x is not True), True)


def validate_site(site: dict):
    return [
        validate_measurements(site['measurements'])
    ]
