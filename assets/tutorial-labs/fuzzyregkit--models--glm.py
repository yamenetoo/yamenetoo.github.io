# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(eta, y):
    mu = exp(eta)
    pearson = (y-mu)/sqrt(mu)
    return {'mu': mu, 'pearson': pearson}

if __name__ == '__main__':
    values = {'eta': 1, 'y': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
