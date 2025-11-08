from hestia_earth.validation.validators.aggregated_shared import (
    validate_id,
)


def test_validate_id_valid():
    assert validate_id({"id": "sugarBeetRoot-region-world-2010-2025"}) is True
    assert validate_id({"id": "sugarBeetRoot-GADM-FRA-2010-2025"}) is True


def test_validate_id_invalid():
    assert validate_id({"id": "sugarBeetRoot-2010-2025"}) == {
        "level": "error",
        "dataPath": ".id",
        "message": "aggregation id must contain a product, region, start, and end year",
    }
