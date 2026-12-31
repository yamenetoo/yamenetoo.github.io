# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(eta, phi):
    mu = 1/(1+exp(-eta))
    a = mu*phi
    b = (1-mu)*phi
    variance = mu*(1-mu)/(1+phi)
    return {'mu': mu, 'a': a, 'b': b, 'variance': variance}

if __name__ == '__main__':
    values = {'eta': 0.5, 'phi': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
