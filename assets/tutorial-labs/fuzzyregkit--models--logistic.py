# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(eta):
    mu = 1/(1+exp(-eta))
    slope = mu*(1-mu)
    odds = exp(eta)
    return {'mu': mu, 'slope': slope, 'odds': odds}

if __name__ == '__main__':
    values = {'eta': 0.5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
