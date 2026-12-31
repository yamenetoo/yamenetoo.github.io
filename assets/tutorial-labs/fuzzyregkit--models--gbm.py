# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(current, tree, eta, actual):
    update = eta*tree
    prediction = current+update
    before = (actual-current)**2
    after = (actual-prediction)**2
    return {'update': update, 'prediction': prediction, 'before': before, 'after': after}

if __name__ == '__main__':
    values = {'current': 10, 'tree': 2, 'eta': 0.1, 'actual': 12}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
