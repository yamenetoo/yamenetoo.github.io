# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(rmse_a, rmse_b, width_a, width_b):
    rmse_change = rmse_b-rmse_a
    width_change = width_b-width_a
    return {'rmse_change': rmse_change, 'width_change': width_change}

if __name__ == '__main__':
    values = {'rmse_a': 1, 'rmse_b': 0.7, 'width_a': 3, 'width_b': 5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
