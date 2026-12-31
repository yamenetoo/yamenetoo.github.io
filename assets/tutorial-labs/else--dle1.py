# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(h, v1, v2):
    before = v1*h+v2*h
    merged = v1+v2
    after = merged*h
    difference = after-before
    return {'before': before, 'merged': merged, 'after': after, 'difference': difference}

if __name__ == '__main__':
    values = {'h': 3, 'v1': 2, 'v2': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
