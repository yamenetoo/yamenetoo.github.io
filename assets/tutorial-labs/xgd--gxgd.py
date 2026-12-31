# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(attempts, failed, sum_sq):
    if not (attempts > 0 and 0 <= failed < attempts and sum_sq >= 0):
        raise ValueError('Conditional MSE requires at least one successful fit')
    success = attempts-failed
    convergence = success/attempts
    conditional_mse = sum_sq/success
    return {'success': success, 'convergence': convergence, 'conditional_mse': conditional_mse}

if __name__ == '__main__':
    values = {'attempts': 100, 'failed': 4, 'sum_sq': 12}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
