# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(last, a, phi):
    one = a+phi*last
    two = a+phi*one
    long_run = a/(1-phi)
    return {'one': one, 'two': two, 'long_run': long_run}

if __name__ == '__main__':
    values = {'last': 10, 'a': 1, 'phi': 0.8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
