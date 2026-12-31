# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, p1, p2, p3):
    r1 = 1 if p1<=alpha else 0
    r2 = 1 if r1==1 and p2<=alpha else 0
    r3 = 1 if r2==1 and p3<=alpha else 0
    rejections = r1+r2+r3
    return {'r1': r1, 'r2': r2, 'r3': r3, 'rejections': rejections}

if __name__ == '__main__':
    values = {'alpha': 0.05, 'p1': 0.01, 'p2': 0.04, 'p3': 0.06}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
