from typing import List


def validate_measurements(measurements: List[dict]):
    contents_ids = ['sandContent', 'siltContent', 'clayContent']
    values = list(filter(lambda v: v['term']['@id'] in contents_ids, measurements))
    return len(values) != len(contents_ids) or 99.5 < sum(map(lambda v: v['value'], values)) < 100.5 or {
        'key': 'measurements',
        'message': 'Sum of Sand, Silt, Clay should equal to 100%'
    }


def validate_site(site: dict) -> bool:
    validations = [
        validate_measurements(site['measurements'])
    ]
    return list(filter(lambda v: v is not True, validations))
