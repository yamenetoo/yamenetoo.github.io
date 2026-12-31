# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(alpha, b):
    lower_prob = alpha/2
    upper_prob = 1-alpha/2
    tail_draws = b*lower_prob
    ideal_arl = 1/alpha
    return {'lower_prob': lower_prob, 'upper_prob': upper_prob, 'tail_draws': tail_draws, 'ideal_arl': ideal_arl}

if __name__ == '__main__':
    values = {'alpha': 0.02, 'b': 10000}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
