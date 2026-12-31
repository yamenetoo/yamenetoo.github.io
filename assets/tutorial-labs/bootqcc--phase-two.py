# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(p, g):
    no_signal = (1-p)**g
    signal = 1-no_signal
    arl = 1/p
    return {'no_signal': no_signal, 'signal': signal, 'arl': arl}

if __name__ == '__main__':
    values = {'p': 0.05, 'g': 20}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
