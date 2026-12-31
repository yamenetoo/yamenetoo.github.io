# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(valid, before, after, pixel_m):
    area_before = before*pixel_m**2/10000
    area_after = after*pixel_m**2/10000
    share_change = 100*(after-before)/valid
    hectare_change = area_after-area_before
    return {'area_before': area_before, 'area_after': area_after, 'share_change': share_change, 'hectare_change': hectare_change}

if __name__ == '__main__':
    values = {'valid': 2000, 'before': 500, 'after': 620, 'pixel_m': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
