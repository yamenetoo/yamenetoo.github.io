# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(count, pixel, valid):
    km2 = count*pixel**2/1000000
    share = 100*count/valid
    return {'km2': km2, 'share': share}

if __name__ == '__main__':
    values = {'count': 500, 'pixel': 10, 'valid': 2000}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
