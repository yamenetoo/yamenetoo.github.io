# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(u1, u2, v1, v2):
    if (u1 == 0 and u2 == 0) or (v1 == 0 and v2 == 0):
        raise ValueError('Spectral angle requires nonzero vectors')
    dot = u1*v1+u2*v2
    cosine = min(1,max(-1,dot/(sqrt(u1**2+u2**2)*sqrt(v1**2+v2**2))))
    angle = atan2(abs(u1*v2-u2*v1),dot)*180/pi
    return {'dot': dot, 'cosine': cosine, 'angle': angle}

if __name__ == '__main__':
    values = {'u1': 1, 'u2': 2, 'v1': 2, 'v2': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
