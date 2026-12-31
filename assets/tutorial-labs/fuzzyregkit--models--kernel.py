# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, h, y1, y2):
    w1 = exp(-0.5*(x/h)**2)
    w2 = exp(-0.5*((x-4)/h)**2)
    prediction = (w1*y1+w2*y2)/(w1+w2)
    return {'w1': w1, 'w2': w2, 'prediction': prediction}

if __name__ == '__main__':
    values = {'x': 1, 'h': 1, 'y1': 4, 'y2': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
