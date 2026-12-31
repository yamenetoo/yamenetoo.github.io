# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(lo_cdf, hi_cdf, point_density):
    interval_prob = hi_cdf-lo_cdf
    log_interval = log(interval_prob)
    log_exact = log(point_density)
    return {'interval_prob': interval_prob, 'log_interval': log_interval, 'log_exact': log_exact}

if __name__ == '__main__':
    values = {'lo_cdf': 0.2, 'hi_cdf': 0.6, 'point_density': 1.8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
