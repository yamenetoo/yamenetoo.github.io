# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(first, second, overlap, planned):
    unique = first+second-min(overlap,first,second)
    missing = max(0,planned-unique)
    coverage = min(1,unique/planned)
    return {'unique': unique, 'missing': missing, 'coverage': coverage}

if __name__ == '__main__':
    values = {'first': 100, 'second': 100, 'overlap': 20, 'planned': 250}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
