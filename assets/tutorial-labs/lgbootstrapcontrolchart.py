# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(r1, r2, r3, r4):
    mean = (r1+r2+r3+r4)/4
    sd = sqrt(((r1-mean)**2+(r2-mean)**2+(r3-mean)**2+(r4-mean)**2)/3)
    mcse = sd/2
    return {'mean': mean, 'sd': sd, 'mcse': mcse}

if __name__ == '__main__':
    values = {'r1': 8, 'r2': 10, 'r3': 14, 'r4': 20}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
