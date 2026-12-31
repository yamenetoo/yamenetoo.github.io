# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x1, dx, y1, dy):
    xmean = x1+dx/2
    ymean = y1+dy/2
    within_slope = dy/dx
    demeaned_y1 = y1-ymean
    return {'xmean': xmean, 'ymean': ymean, 'within_slope': within_slope, 'demeaned_y1': demeaned_y1}

if __name__ == '__main__':
    values = {'x1': 1, 'dx': 2, 'y1': 4, 'dy': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
