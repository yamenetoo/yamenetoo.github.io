# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(release, delay, memory, lag):
    arrival = release+delay
    relative_kernel = lag**(-memory)
    return {'arrival': arrival, 'relative_kernel': relative_kernel}

if __name__ == '__main__':
    values = {'release': 10, 'delay': 4, 'memory': 0.7, 'lag': 5}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
