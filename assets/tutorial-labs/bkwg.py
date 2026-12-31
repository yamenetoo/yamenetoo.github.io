# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(u, a, b):
    power = u**a
    kw = 1-(1-power)**b
    cdf = kw
    return {'power': power, 'kw': kw, 'cdf': cdf}

if __name__ == '__main__':
    values = {'u': 0.4, 'a': 2, 'b': 3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
