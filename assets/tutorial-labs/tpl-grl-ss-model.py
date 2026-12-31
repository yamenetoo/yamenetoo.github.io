# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(prob, k):
    conditional = prob**k
    single = prob
    difference = single-conditional
    return {'conditional': conditional, 'single': single, 'difference': difference}

if __name__ == '__main__':
    values = {'prob': 0.8, 'k': 3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
