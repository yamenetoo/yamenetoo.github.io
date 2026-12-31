# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(generators, sizes, reps, success):
    if not (success<=reps): raise ValueError('Invalid input combination')
    total = generators*sizes*reps
    recovery = success/reps
    mcse = sqrt(recovery*(1-recovery)/reps) if success<=reps else 0
    return {'total': total, 'recovery': recovery, 'mcse': mcse}

if __name__ == '__main__':
    values = {'generators': 4, 'sizes': 3, 'reps': 500, 'success': 460}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
