# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, y, slope):
    vertical2 = (y-slope*x)**2
    orthogonal2 = vertical2/(1+slope**2)
    return {'vertical2': vertical2, 'orthogonal2': orthogonal2}

if __name__ == '__main__':
    values = {'x': 2, 'y': 3, 'slope': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
