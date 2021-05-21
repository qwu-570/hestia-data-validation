from hestia_earth.validation.geojson import get_geojson_area


def test_get_geojson_area():
    expected = 51120789339.6
    coordinates = [[[-180, -90], [-180, 90], [180, 90], [180, -90], [-180, -90]]]

    assert get_geojson_area({
        'type': 'Polygon',
        'coordinates': coordinates
    }) == expected

    assert get_geojson_area({
        'type': 'MultiPolygon',
        'coordinates': [coordinates]
    }) == expected

    assert get_geojson_area({
        'type': 'FeatureCollection',
        'features': [{
            'type': 'Feature',
            'geometry': {
                'type': 'Polygon',
                'coordinates': coordinates
            }
        }]
    }) == expected

    assert get_geojson_area({
        'type': 'GeometryCollection',
        'geometries': [{
            'type': 'Feature',
            'geometry': {
                'type': 'Polygon',
                'coordinates': coordinates
            }
        }]
    }) == expected
