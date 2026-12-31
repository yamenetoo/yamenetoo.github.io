# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(n, k):
    base = floor(n/k)
    larger = n-k*base
    small_test = base
    large_test = base+1 if larger>0 else base
    min_train = n-large_test
    return {'base': base, 'larger': larger, 'small_test': small_test, 'large_test': large_test, 'min_train': min_train}

if __name__ == '__main__':
    values = {'n': 60, 'k': 5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
