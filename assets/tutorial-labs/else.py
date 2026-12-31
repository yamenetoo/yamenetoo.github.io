# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, y, w):
    z = w*x+(1-w)*y
    conditional_variance = w**2+(1-w)**2
    return {'z': z, 'conditional_variance': conditional_variance}

if __name__ == '__main__':
    values = {'x': 4, 'y': 10, 'w': 0.75}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
