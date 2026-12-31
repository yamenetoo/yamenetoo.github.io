# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(a, b, c, overhead):
    serial = a+b+c
    parallel = max(a,b,c)+overhead
    speedup = serial/parallel
    saved = serial-parallel
    return {'serial': serial, 'parallel': parallel, 'speedup': speedup, 'saved': saved}

if __name__ == '__main__':
    values = {'a': 6, 'b': 9, 'c': 12, 'overhead': 3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
