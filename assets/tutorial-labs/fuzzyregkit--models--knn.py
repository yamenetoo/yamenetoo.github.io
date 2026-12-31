# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(k, y1, y2, y3):
    prediction = (y1+(y2 if k>=2 else 0)+(y3 if k>=3 else 0))/k
    return {'prediction': prediction}

if __name__ == '__main__':
    values = {'k': 2, 'y1': 5, 'y2': 7, 'y3': 9}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
