# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(r1, r2, r3):
    series = r1*r2*r3
    parallel = 1-(1-r1)*(1-r2)*(1-r3)
    two_of_three = r1*r2*(1-r3)+r1*(1-r2)*r3+(1-r1)*r2*r3+series
    return {'series': series, 'parallel': parallel, 'two_of_three': two_of_three}

if __name__ == '__main__':
    values = {'r1': 0.8, 'r2': 0.9, 'r3': 0.85}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
