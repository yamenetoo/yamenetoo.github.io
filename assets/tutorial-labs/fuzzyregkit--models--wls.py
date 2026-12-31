# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(w, y1, y2):
    weighted = (w*y1+y2)/(w+1)
    unweighted = (y1+y2)/2
    return {'weighted': weighted, 'unweighted': unweighted}

if __name__ == '__main__':
    values = {'w': 3, 'y1': 4, 'y2': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
