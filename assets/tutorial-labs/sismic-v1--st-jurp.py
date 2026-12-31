# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(record_year, end_year):
    censored_wait = end_year-record_year
    return {'censored_wait': censored_wait}

if __name__ == '__main__':
    values = {'record_year': 2015, 'end_year': 2025}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
