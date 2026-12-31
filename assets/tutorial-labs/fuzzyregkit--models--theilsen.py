# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(y1, y2, y3):
    s12 = y2-y1
    s13 = (y3-y1)/2
    s23 = y3-y2
    slope = s12+s13+s23-min(s12,s13,s23)-max(s12,s13,s23)
    return {'s12': s12, 's13': s13, 's23': s23, 'slope': slope}

if __name__ == '__main__':
    values = {'y1': 0, 'y2': 2, 'y3': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
