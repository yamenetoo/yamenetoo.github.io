# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(n, family, tolerance):
    delta = 0.05/(2*family)
    upper = 1-delta**(1/n)
    required_n = ceil(log(delta)/log(1-tolerance))
    within = 1 if upper<=tolerance else 0
    return {'delta': delta, 'upper': upper, 'required_n': required_n, 'within': within}

if __name__ == '__main__':
    values = {'n': 100, 'family': 1, 'tolerance': 0.05}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
