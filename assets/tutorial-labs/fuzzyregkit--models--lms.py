# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(outlier):
    median_sq = (1+4)/2
    mean_sq = (0+1+4+outlier**2)/4
    return {'median_sq': median_sq, 'mean_sq': mean_sq}

if __name__ == '__main__':
    values = {'outlier': 100}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
