from hestia_earth.validation.utils import _list_has_props


def test_list_has_props():
    value1 = {'id': 1}
    value2 = {'type': 'type'}
    values = [value1, value2]
    assert list(_list_has_props(values, ['id'])) == [value1]
