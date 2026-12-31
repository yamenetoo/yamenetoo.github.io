# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(w, y1, y2):
    w2 = 1-w
    prediction = w*y1+w2*y2
    return {'w2': w2, 'prediction': prediction}

if __name__ == '__main__':
    values = {'w': 0.25, 'y1': 4, 'y2': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
