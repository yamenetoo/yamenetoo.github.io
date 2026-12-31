# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(n, success, lower, upper):
    if not (success<=n): raise ValueError('Invalid input combination')
    proportion = success/n
    se = sqrt(proportion*(1-proportion)/n)
    range_width = upper-lower
    return {'proportion': proportion, 'se': se, 'range_width': range_width}

if __name__ == '__main__':
    values = {'n': 100, 'success': 75, 'lower': 0.1, 'upper': 0.9}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
