# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(local_amount, rate):
    foreign_amount = local_amount/rate
    round_trip = foreign_amount*rate
    return {'foreign_amount': foreign_amount, 'round_trip': round_trip}

if __name__ == '__main__':
    values = {'local_amount': 1750, 'rate': 250}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
