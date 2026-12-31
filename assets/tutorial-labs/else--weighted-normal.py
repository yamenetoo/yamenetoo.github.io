# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(w, sigma1, sigma2):
    variance = w**2*sigma1**2+(1-w)**2*sigma2**2
    sd = sqrt(variance)
    return {'variance': variance, 'sd': sd}

if __name__ == '__main__':
    values = {'w': 0.5, 'sigma1': 1, 'sigma2': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
