# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(a, b, c, communication):
    work = a+b+c
    path = a+b+communication
    parallel = max(path,c)
    speedup = work/parallel
    return {'work': work, 'path': path, 'parallel': parallel, 'speedup': speedup}

if __name__ == '__main__':
    values = {'a': 8, 'b': 5, 'c': 9, 'communication': 2}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
