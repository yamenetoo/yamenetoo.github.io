# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(w1, w2, f1, f2):
    normalized1 = w1/(w1+w2)
    prediction = (w1*f1+w2*f2)/(w1+w2)
    return {'normalized1': normalized1, 'prediction': prediction}

if __name__ == '__main__':
    values = {'w1': 0.25, 'w2': 0.75, 'f1': 4, 'f2': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
