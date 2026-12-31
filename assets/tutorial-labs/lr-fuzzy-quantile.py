# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, c, l, r):
    left_endpoint = c-l*(1-alpha)
    right_endpoint = c+r*(1-alpha)
    midpoint = (left_endpoint+right_endpoint)/2
    asymmetry = midpoint-c
    return {'left_endpoint': left_endpoint, 'right_endpoint': right_endpoint, 'midpoint': midpoint, 'asymmetry': asymmetry}

if __name__ == '__main__':
    values = {'alpha': 0.8, 'c': 8, 'l': 2, 'r': 5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
