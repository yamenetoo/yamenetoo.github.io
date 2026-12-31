# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(w, t1, t2, lam):
    fit = w*t1+(1-w)*t2
    penalty = lam*(t1**2+t2**2)
    return {'fit': fit, 'penalty': penalty}

if __name__ == '__main__':
    values = {'w': 0.25, 't1': 4, 't2': 8, 'lam': 0.5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
