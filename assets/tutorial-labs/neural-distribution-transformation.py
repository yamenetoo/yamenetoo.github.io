# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, mu, sigma):
    linear_quantile = mu+sigma*x
    target = exp(linear_quantile)
    derivative = sigma*target
    return {'linear_quantile': linear_quantile, 'target': target, 'derivative': derivative}

if __name__ == '__main__':
    values = {'x': 1, 'mu': 0, 'sigma': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
