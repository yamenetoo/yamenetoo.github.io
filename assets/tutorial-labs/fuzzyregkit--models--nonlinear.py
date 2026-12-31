# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, a, b, y):
    prediction = a*exp(b*x)
    residual = y-prediction
    squared = residual**2
    return {'prediction': prediction, 'residual': residual, 'squared': squared}

if __name__ == '__main__':
    values = {'x': 2, 'a': 2, 'b': 0.5, 'y': 6}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
