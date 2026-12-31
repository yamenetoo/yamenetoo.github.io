# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(h, c, y):
    needed_spread = abs(y-c)/(1-h)
    lo = c-needed_spread*(1-h)
    hi = c+needed_spread*(1-h)
    return {'needed_spread': needed_spread, 'lo': lo, 'hi': hi}

if __name__ == '__main__':
    values = {'h': 0.5, 'c': 10, 'y': 13}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
