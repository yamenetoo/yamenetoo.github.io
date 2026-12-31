# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(count1, ratio, dm):
    count2 = count1*ratio
    b = -log(ratio)/log(10)/dm
    return {'count2': count2, 'b': b}

if __name__ == '__main__':
    values = {'count1': 1000, 'ratio': 0.1, 'dm': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
