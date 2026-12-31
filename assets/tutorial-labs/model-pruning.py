# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(inputs, hidden, remaining, outputs):
    kept = min(hidden,remaining)
    original_params = (inputs+1)*hidden+(hidden+1)*outputs
    reduced_params = (inputs+1)*kept+(kept+1)*outputs
    retained = reduced_params/original_params
    return {'kept': kept, 'original_params': original_params, 'reduced_params': reduced_params, 'retained': retained}

if __name__ == '__main__':
    values = {'inputs': 100, 'hidden': 120, 'remaining': 90, 'outputs': 10}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
