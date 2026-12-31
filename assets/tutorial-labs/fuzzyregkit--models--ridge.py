# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(lam, xtx, xty):
    ols = xty/xtx
    ridge = xty/(xtx+lam)
    shrinkage = xtx/(xtx+lam)
    return {'ols': ols, 'ridge': ridge, 'shrinkage': shrinkage}

if __name__ == '__main__':
    values = {'lam': 4, 'xtx': 4, 'xty': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
