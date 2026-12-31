# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(theta1, theta2, w):
    posterior_mean = w*theta1+(1-w)*theta2
    posterior_var = w*(theta1-posterior_mean)**2+(1-w)*(theta2-posterior_mean)**2
    return {'posterior_mean': posterior_mean, 'posterior_var': posterior_var}

if __name__ == '__main__':
    values = {'theta1': 1, 'theta2': 5, 'w': 0.3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
