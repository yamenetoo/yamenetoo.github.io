# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(shape, scale, spread, alpha):
    mean_center = shape*scale
    sd_center = sqrt(shape)*scale
    cut_lower = mean_center-spread*(1-alpha)
    cut_upper = mean_center+spread*(1-alpha)
    return {'mean_center': mean_center, 'sd_center': sd_center, 'cut_lower': cut_lower, 'cut_upper': cut_upper}

if __name__ == '__main__':
    values = {'shape': 3, 'scale': 2, 'spread': 0.6, 'alpha': 0.5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
