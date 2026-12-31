# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, b0, b1, b2):
    linear = b0+b1*x
    quadratic = b2*x**2
    prediction = linear+quadratic
    derivative = b1+2*b2*x
    return {'linear': linear, 'quadratic': quadratic, 'prediction': prediction, 'derivative': derivative}

if __name__ == '__main__':
    values = {'x': 2, 'b0': 1, 'b1': 2, 'b2': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
