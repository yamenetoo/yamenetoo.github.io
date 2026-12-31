# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(cov1, cov2):
    norm = sqrt(cov1**2+cov2**2)
    w1 = cov1/norm
    w2 = cov2/norm
    cov_projection = w1*cov1+w2*cov2
    return {'norm': norm, 'w1': w1, 'w2': w2, 'cov_projection': cov_projection}

if __name__ == '__main__':
    values = {'cov1': 2, 'cov2': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
