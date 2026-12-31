# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(obs_c, pred_c, obs_l, pred_l):
    obs_a = obs_c-obs_l
    pred_a = pred_c-pred_l
    obs_b = obs_c+4
    pred_b = pred_c+2
    distance2 = (obs_a-pred_a)**2+(obs_c-pred_c)**2+(obs_b-pred_b)**2
    return {'obs_a': obs_a, 'pred_a': pred_a, 'obs_b': obs_b, 'pred_b': pred_b, 'distance2': distance2}

if __name__ == '__main__':
    values = {'obs_c': 10, 'pred_c': 11, 'obs_l': 2, 'pred_l': 3}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
