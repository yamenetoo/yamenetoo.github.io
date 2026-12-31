# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(work, span, workers):
    ideal_time = max(span,work/workers)
    speedup_bound = work/ideal_time
    parallelism = work/span
    return {'ideal_time': ideal_time, 'speedup_bound': speedup_bound, 'parallelism': parallelism}

if __name__ == '__main__':
    values = {'work': 72, 'span': 24, 'workers': 4}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
