# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(u, epsilon, cost):
    loss = max(0,abs(u)-epsilon)
    weighted = cost*loss
    return {'loss': loss, 'weighted': weighted}

if __name__ == '__main__':
    values = {'u': 1.2, 'epsilon': 0.5, 'cost': 2}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
