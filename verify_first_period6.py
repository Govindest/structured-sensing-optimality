"""Certified branch cover excluding every earlier length-six phase change."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations

from verify_crossing import V, W, cost, deriv, diff, h, l

cost = lru_cache(maxsize=256)(cost)
deriv = lru_cache(maxsize=256)(deriv)
WORDS = sorted({min(w[k:]+w[:k] for k in range(6)) for w in
                map(''.join, permutations('AAABBC'))} - {W})


def certify(word, left, right):
    pending = [(left, right, 0)]
    leaves = 0
    while pending:
        a, b, depth = pending.pop()
        midpoint = (a+b)/2
        at_a = diff(cost(word,a),cost(W,a))[0]
        at_b = diff(cost(word,b),cost(W,b))[0]
        lo, hi = diff(deriv(word,a,b),deriv(W,a,b))
        if ((lo >= 0 and at_a > 0) or
            (hi <= 0 and at_b > 0) or
            diff(cost(word,midpoint),cost(W,midpoint))[0] >
                (b-a)/2*max(abs(lo),abs(hi))):
            leaves += 1
        else:
            assert depth < 80, (word, str(a), str(b))
            pending.extend(((a,midpoint,depth+1),(midpoint,b,depth+1)))
    return leaves


if __name__ == '__main__':
    for word in WORDS:
        upper = l if word == V else h
        print(word, certify(word,Q(31,1000),upper), flush=True)
