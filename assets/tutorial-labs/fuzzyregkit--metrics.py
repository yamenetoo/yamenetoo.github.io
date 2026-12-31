# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(shift, pred_l, pred_r):
    pl = 10+shift-pred_l
    pu = 10+shift+pred_r
    intersection = max(0,min(14,pu)-max(8,pl))
    union = 6+pu-pl-intersection
    iou = intersection/union
    contains = 1 if pl<=8 and pu>=14 else 0
    return {'pl': pl, 'pu': pu, 'intersection': intersection, 'union': union, 'iou': iou, 'contains': contains}

if __name__ == '__main__':
    values = {'shift': 1, 'pred_l': 1, 'pred_r': 3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
