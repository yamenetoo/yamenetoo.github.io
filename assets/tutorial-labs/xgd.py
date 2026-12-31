# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(theta, e1, e2, e3):
    mean = (e1+e2+e3)/3
    bias = mean-theta
    mse = ((e1-theta)**2+(e2-theta)**2+(e3-theta)**2)/3
    rmse = sqrt(mse)
    variance = ((e1-mean)**2+(e2-mean)**2+(e3-mean)**2)/3
    return {'mean': mean, 'bias': bias, 'mse': mse, 'rmse': rmse, 'variance': variance}

if __name__ == '__main__':
    values = {'theta': 4, 'e1': 3, 'e2': 4, 'e3': 5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
