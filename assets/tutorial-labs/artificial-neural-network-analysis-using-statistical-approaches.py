# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(n, full, extra):
    if not (full+extra<=n): raise ValueError('Invalid input combination')
    error_full = full/n
    error_reduced = (full+extra)/n
    loss_pp = 100*(error_reduced-error_full)
    return {'error_full': error_full, 'error_reduced': error_reduced, 'loss_pp': loss_pp}

if __name__ == '__main__':
    values = {'n': 400, 'full': 20, 'extra': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
