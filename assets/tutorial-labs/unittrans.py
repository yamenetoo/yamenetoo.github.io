# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x):
    y = 1/(1+x)
    inverse = 1/y-1
    abs_derivative = 1/(1+x)**2
    return {'y': y, 'inverse': inverse, 'abs_derivative': abs_derivative}

if __name__ == '__main__':
    values = {'x': 3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
