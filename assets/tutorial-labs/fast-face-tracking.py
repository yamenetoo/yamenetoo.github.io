# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(tp, fp, fn):
    precision = tp/(tp+fp)
    recall = tp/(tp+fn)
    f1 = 2*tp/(2*tp+fp+fn)
    return {'precision': precision, 'recall': recall, 'f1': f1}

if __name__ == '__main__':
    values = {'tp': 30, 'fp': 10, 'fn': 20}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
