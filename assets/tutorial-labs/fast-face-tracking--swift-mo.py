# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(score1, score2, score3, threshold):
    maximum = max(score1,score2,score3)
    signal = 1 if maximum>threshold else 0
    margin = maximum-threshold
    return {'maximum': maximum, 'signal': signal, 'margin': margin}

if __name__ == '__main__':
    values = {'score1': 2, 'score2': 5.2, 'score3': 3, 'threshold': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
