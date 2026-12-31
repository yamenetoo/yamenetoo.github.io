# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, center, left, right):
    lower = center-left*(1-alpha)
    upper = center+right*(1-alpha)
    width = upper-lower
    return {'lower': lower, 'upper': upper, 'width': width}

if __name__ == '__main__':
    values = {'alpha': 0.5, 'center': 10, 'left': 2, 'right': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
