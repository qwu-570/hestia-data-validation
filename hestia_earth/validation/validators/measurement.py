from statistics import mean


def _measurement_value_average(measurement: dict): return mean(measurement.get('value', [0]))
