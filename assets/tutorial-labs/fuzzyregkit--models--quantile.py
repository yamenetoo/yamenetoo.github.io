# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(tau, y, q):
    u = y-q
    loss = tau*u if u>=0 else (tau-1)*u
    absolute = abs(u)
    return {'u': u, 'loss': loss, 'absolute': absolute}

if __name__ == '__main__':
    values = {'tau': 0.8, 'y': 12, 'q': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
