# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, p1, p2, p3):
    r1 = 1 if p1<=alpha else 0
    r2 = 1 if p2<=alpha/3 else 0
    r3 = 1 if p3<=alpha*2/3 else 0
    selected = r1+r2+r3
    return {'r1': r1, 'r2': r2, 'r3': r3, 'selected': selected}

if __name__ == '__main__':
    values = {'alpha': 0.015, 'p1': 0.012, 'p2': 0.025, 'p3': 0.004}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
