# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(x, peak):
    rising = x/peak
    falling = (10-x)/(10-peak)
    membership = max(0,min(rising,falling))
    return {'rising': rising, 'falling': falling, 'membership': membership}

if __name__ == '__main__':
    values = {'x': 3, 'peak': 5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
