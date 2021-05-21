from hestia_earth.validation.gee import _id_to_level


def test_id_to_level():
    assert _id_to_level('GADM-ITA') == 0
    assert _id_to_level('GADM-ITA.16_1') == 1
    assert _id_to_level('GADM-ITA.16.10_1') == 2
    assert _id_to_level('GADM-ITA.16.10.3_1') == 3
    assert _id_to_level('GADM-RWA.5.3.10.4_1') == 4
    assert _id_to_level('GADM-RWA.5.3.10.4.3_1') == 5
