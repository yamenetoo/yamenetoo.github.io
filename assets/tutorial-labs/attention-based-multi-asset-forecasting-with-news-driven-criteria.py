# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(cutoff, published, delay):
    available = published+delay
    minutes_before = cutoff-available
    eligible = 1 if available<=cutoff else 0
    return {'available': available, 'minutes_before': minutes_before, 'eligible': eligible}

if __name__ == '__main__':
    values = {'cutoff': 720, 'published': 715, 'delay': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
