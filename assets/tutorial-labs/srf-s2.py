# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(rho1, rho2, rho3, w2):
    weighted_sum = rho1+w2*rho2+rho3
    weight_total = 2+w2
    band = weighted_sum/weight_total
    return {'weighted_sum': weighted_sum, 'weight_total': weight_total, 'band': band}

if __name__ == '__main__':
    values = {'rho1': 0.1, 'rho2': 0.3, 'rho3': 0.6, 'w2': 2}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
