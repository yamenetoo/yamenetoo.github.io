# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(width, height, pixel):
    nx = ceil(width/pixel)
    ny = ceil(height/pixel)
    cells = nx*ny
    approx_mb = cells*4/1000000
    return {'nx': nx, 'ny': ny, 'cells': cells, 'approx_mb': approx_mb}

if __name__ == '__main__':
    values = {'width': 1000, 'height': 1000, 'pixel': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
