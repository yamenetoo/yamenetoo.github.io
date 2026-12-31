# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(total, editable, references, resolved):
    equation_rate = min(editable,total)/total
    reference_rate = min(resolved,references)/references
    return {'equation_rate': equation_rate, 'reference_rate': reference_rate}

if __name__ == '__main__':
    values = {'total': 12, 'editable': 9, 'references': 8, 'resolved': 7}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
