# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(z, lam, w):
    threshold = lam*w
    beta = max(0,z-threshold)-max(0,-z-threshold)
    return {'threshold': threshold, 'beta': beta}

if __name__ == '__main__':
    values = {'z': 3, 'lam': 1, 'w': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
