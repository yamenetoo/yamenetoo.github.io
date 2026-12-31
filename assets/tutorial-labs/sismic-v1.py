# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(m1, m2, m3, m4):
    record1 = 1
    record2 = 1 if m2>m1 else 0
    record3 = 1 if m3>max(m1,m2) else 0
    record4 = 1 if m4>max(m1,m2,m3) else 0
    total = record1+record2+record3+record4
    return {'record1': record1, 'record2': record2, 'record3': record3, 'record4': record4, 'total': total}

if __name__ == '__main__':
    values = {'m1': 2.8, 'm2': 3.1, 'm3': 3.1, 'm4': 3.6}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
