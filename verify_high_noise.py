"""Exact gap-variance comparison for the ten period-six rotations."""
from fractions import Fraction as Q
from itertools import accumulate

from verify_crossing import V, gaps
from verify_first_period6 import WORDS, W


def drift_variance(word, letter):
    distances = gaps(word, letter)
    mean = Q(6, len(distances))
    drift = list(accumulate(distance - mean for distance in distances))
    return sum(value**2 for value in drift)/len(drift) - (sum(drift)/len(drift))**2


if __name__ == '__main__':
    for word in sorted(WORDS + [W]):
        va, vb, vc = [drift_variance(word, label) for label in 'ABC']
        assert vc == 0
        if word == V:
            assert va == 0 and vb == Q(1,4)
        else:
            assert va >= Q(2,9) and vb >= 0
        print(word, va, vb, vc)
    assert Q(1,16*3) < Q(4,81*2)
