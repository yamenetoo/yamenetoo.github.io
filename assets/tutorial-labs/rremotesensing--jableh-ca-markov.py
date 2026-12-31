# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(cells, p):
    changed = cells*p
    remain = cells*(1-p)
    return {'changed': changed, 'remain': remain}

if __name__ == '__main__':
    values = {'cells': 500, 'p': 0.08}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
