# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, w, b, v):
    preactivation = w*x+b
    hidden = max(0,preactivation)
    prediction = v*hidden
    return {'preactivation': preactivation, 'hidden': hidden, 'prediction': prediction}

if __name__ == '__main__':
    values = {'x': 2, 'w': 2, 'b': -1, 'v': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
