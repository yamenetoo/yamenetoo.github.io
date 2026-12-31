# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(success, n):
    reliability = success/n
    mcse = sqrt(reliability*(1-reliability)/n)
    halfwidth = 1.96*mcse
    return {'reliability': reliability, 'mcse': mcse, 'halfwidth': halfwidth}

if __name__ == '__main__':
    values = {'success': 730, 'n': 1000}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
