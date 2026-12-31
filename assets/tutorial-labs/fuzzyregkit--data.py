# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, m, l, r):
    a = m-l
    b = m+r
    cut_left = a+alpha*(m-a)
    cut_right = b-alpha*(b-m)
    return {'a': a, 'b': b, 'cut_left': cut_left, 'cut_right': cut_right}

if __name__ == '__main__':
    values = {'alpha': 0.5, 'm': 10, 'l': 2, 'r': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
