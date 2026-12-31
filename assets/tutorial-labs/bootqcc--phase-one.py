# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, draws):
    lower = alpha/2
    upper = 1-alpha/2
    expected_tail = draws*lower
    tail_sd = sqrt(draws*lower*(1-lower))
    return {'lower': lower, 'upper': upper, 'expected_tail': expected_tail, 'tail_sd': tail_sd}

if __name__ == '__main__':
    values = {'alpha': 0.01, 'draws': 10000}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
