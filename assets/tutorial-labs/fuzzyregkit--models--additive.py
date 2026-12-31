# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, z, b0):
    term1 = 2*x
    term2 = 0.5*z**2
    prediction = b0+term1+term2
    return {'term1': term1, 'term2': term2, 'prediction': prediction}

if __name__ == '__main__':
    values = {'x': 2, 'z': 3, 'b0': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
