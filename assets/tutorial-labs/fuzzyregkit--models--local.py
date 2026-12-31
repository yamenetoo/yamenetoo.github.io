# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, x0, a, b):
    offset = x-x0
    prediction = a+b*offset
    return {'offset': offset, 'prediction': prediction}

if __name__ == '__main__':
    values = {'x': 4, 'x0': 3, 'a': 5, 'b': 2}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
