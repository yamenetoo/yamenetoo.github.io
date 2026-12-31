# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(tau, u, lam, beta):
    check = tau*u if u>=0 else (tau-1)*u
    penalty = lam*abs(beta)
    objective = check+penalty
    return {'check': check, 'penalty': penalty, 'objective': objective}

if __name__ == '__main__':
    values = {'tau': 0.8, 'u': 2, 'lam': 0.3, 'beta': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
