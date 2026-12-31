# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(theta, e1, e2):
    mse = ((e1-theta)**2+(e2-theta)**2)/2
    bias = (e1+e2)/2-theta
    rmse = sqrt(mse)
    return {'mse': mse, 'bias': bias, 'rmse': rmse}

if __name__ == '__main__':
    values = {'theta': 2, 'e1': 1.8, 'e2': 2.2}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
