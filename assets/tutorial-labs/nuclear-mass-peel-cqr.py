# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(correction, lower, width, observed):
    lo = lower-correction
    hi = lower+width+correction
    new_width = hi-lo
    covered = 1 if lo<=observed and observed<=hi else 0
    return {'lo': lo, 'hi': hi, 'new_width': new_width, 'covered': covered}

if __name__ == '__main__':
    values = {'correction': 1.2, 'lower': 25, 'width': 5, 'observed': 31}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
