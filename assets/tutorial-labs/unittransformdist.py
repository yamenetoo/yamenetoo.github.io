# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(y, rate):
    inverse = 1/y-1
    survival = exp(-rate*inverse)
    baseline_pdf = rate*survival
    transformed_pdf = baseline_pdf/y**2
    return {'inverse': inverse, 'survival': survival, 'baseline_pdf': baseline_pdf, 'transformed_pdf': transformed_pdf}

if __name__ == '__main__':
    values = {'y': 0.5, 'rate': 1}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
