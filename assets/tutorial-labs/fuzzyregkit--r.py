# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(n, test_pct):
    test = floor(n*test_pct/100)
    train = n-test
    return {'test': test, 'train': train}

if __name__ == '__main__':
    values = {'n': 200, 'test_pct': 20}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
