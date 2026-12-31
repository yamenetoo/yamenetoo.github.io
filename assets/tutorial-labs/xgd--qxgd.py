# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(empirical, fitted):
    difference = fitted-empirical
    relative = 100*difference/empirical
    return {'difference': difference, 'relative': relative}

if __name__ == '__main__':
    values = {'empirical': 10, 'fitted': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
