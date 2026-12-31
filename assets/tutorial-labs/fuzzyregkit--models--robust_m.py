# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(u, delta):
    quadratic = 0.5*u**2
    huber = quadratic if abs(u)<=delta else delta*(abs(u)-delta/2)
    score = max(-delta,min(u,delta))
    return {'quadratic': quadratic, 'huber': huber, 'score': score}

if __name__ == '__main__':
    values = {'u': 4, 'delta': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
