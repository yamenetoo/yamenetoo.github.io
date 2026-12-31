# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(k1, ll1, k2, ll2, n):
    aic1 = 2*k1-2*ll1
    aic2 = 2*k2-2*ll2
    bic1 = k1*log(n)-2*ll1
    bic2 = k2*log(n)-2*ll2
    return {'aic1': aic1, 'aic2': aic2, 'bic1': bic1, 'bic2': bic2}

if __name__ == '__main__':
    values = {'k1': 2, 'll1': -40, 'k2': 4, 'll2': -38, 'n': 100}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
