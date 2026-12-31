# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(b, exceed, alpha):
    p = (1+exceed)/(b+1)
    resolution = 1/(b+1)
    reject = 1 if p<=alpha else 0
    return {'p': p, 'resolution': resolution, 'reject': reject}

if __name__ == '__main__':
    values = {'b': 999, 'exceed': 24, 'alpha': 0.05}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
