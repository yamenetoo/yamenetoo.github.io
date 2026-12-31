# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(p, groups):
    arl = 1/p
    survival = (1-p)**groups
    alarm = 1-survival
    return {'arl': arl, 'survival': survival, 'alarm': alarm}

if __name__ == '__main__':
    values = {'p': 0.01, 'groups': 50}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
