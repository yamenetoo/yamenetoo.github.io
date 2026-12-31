# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(y, variance, noise):
    gain = variance/(variance+noise)
    mean = gain*y
    posterior_variance = variance-variance**2/(variance+noise)
    return {'gain': gain, 'mean': mean, 'posterior_variance': posterior_variance}

if __name__ == '__main__':
    values = {'y': 6, 'variance': 1, 'noise': 0.5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
