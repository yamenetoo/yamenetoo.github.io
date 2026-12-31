# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(rho):
    squared_distance = 2*(1-rho)
    distance = sqrt(squared_distance)
    return {'squared_distance': squared_distance, 'distance': distance}

if __name__ == '__main__':
    values = {'rho': 0.875}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
