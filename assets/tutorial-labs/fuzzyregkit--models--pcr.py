# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(rho):
    eig1 = 1+rho
    eig2 = 1-rho
    variance_share = eig1/2
    return {'eig1': eig1, 'eig2': eig2, 'variance_share': variance_share}

if __name__ == '__main__':
    values = {'rho': 0.8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
