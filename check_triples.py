"""Two exact checks of the binary and ternary triple bounds. Standard Python 3.11+.
The rotation checks use integers and independent inspection of the orbit.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def lower():
    fixed = {1, 3, 4}
    rows = []
    frontier = [""]
    for n in range(1, 9):
        frontier = [w+b for w in frontier for b in "01" if all(
            (w+b)[-d-2:-d] != (w+b)[-2:] for d in fixed if d+2 <= n)]
        direct = []
        for bits in product("01", repeat=n):
            words = [bits[i:i+2] for i in range(n-1)]
            if all(words[i] != words[j] for i, j in combinations(range(n-1), 2)
                   if j-i in fixed):
                direct.append("".join(bits))
        assert direct == frontier
        if n >= 5:
            rows.append(len(frontier))
        if n == 7:
            assert frontier == ["0010100", "1101011"]
    assert rows == [10, 6, 2, 0]
    return rows


def elementary(q, t, a, c, alphabet):
    if alphabet == 2:
        u = min(2*t, q-2*t)
        bound = max(u, q-2*u)
    else:
        u = 3*t % q
        bound = max(u, q-u)
    for d in (a, c, a+c):
        residue = t*d % q
        if alphabet*min(residue, q-residue) < bound:
            return False
    return True


def metric(q, t, alphabet):
    # Independently sort the breakpoints on a circle of integral circumference.
    length = 5-alphabet
    size = alphabet*q
    ends = sorted({(z*q-j*t*alphabet) % size
                   for j in range(length) for z in range(alphabet)})
    gaps = [b-a for a, b in zip(ends, ends[1:]+[ends[0]+size])]
    signatures = [tuple(((e+t*j*alphabet) % size)//q for j in range(length))
                  for e in ends]
    assert len(set(signatures)) == len(ends)
    if alphabet == 2:
        u = min(2*t, q-2*t)
        assert max(gaps) == max(u, q-2*u)
    else:
        u = 3*t % q
        assert max(gaps) == max(u, q-u)


def orbit(q, t, a, c, alphabet):
    # Direct comparison throughout a whole cyclic period. No gap formula.
    x = [alphabet*((i*t) % q)//q for i in range(q)]
    words = [tuple(x[(j+i) % q] for i in range(5-alphabet)) for j in range(q)]
    for j in range(q):
        assert len({words[j], words[(j+a) % q], words[(j+a+c) % q]}) == 3
        assert len({words[j], words[(j+c) % q], words[(j+a+c) % q]}) == 3


def leftover(alphabet):
    choices = [(q, t) for q in range(2, 54) for t in range(1, q//2+1)]
    for q, t in choices:
        metric(q, t, alphabet)
    counts = Counter()
    for a in range(1, 109):
        for c in range(a, max(4*a, 12)):
            if a >= 24 and c-a >= 16:
                continue
            for q, t in choices:
                if elementary(q, t, a, c, alphabet):
                    orbit(q, t, a, c, alphabet)
                    counts[q] += 1
                    break
            else:
                raise AssertionError((a, c))
    assert sum(counts.values()) == 2200
    return dict(sorted(counts.items()))


def analytic(a, c, alphabet):
    # Rational representatives corresponding to each infinite range.
    from math import ceil
    F = Fraction
    h = c-a
    if c >= max(4*a, 12):
        lo0, hi0 = (F(1, 8), F(3, 8)) if alphabet == 2 else (F(1, 12), F(1, 4))
        if a == 1:
            if alphabet == 2:
                lo, hi = F(1, 4), F(3, 8)
            else:
                lo, hi = F(5, 12), F(1, 2)
            phase = F(1, 4)
        else:
            for z in (F(1, 4), F(1, 2)):
                m = ceil(a*lo0-z)
                lo = (m+z)/a
                hi = lo + F(1, 4*a)
                phase = F(1, 4) if z == F(1, 4) else F(3, 4)
                if hi <= hi0:
                    break
            else:
                raise AssertionError(a)
        theta = (ceil(c*lo-phase)+phase)/c
        assert lo <= theta <= hi
        kind = 1
    elif a >= 24 and h >= 16:
        g = F(1, 6)+F(1, a)
        p = ceil(F(a, 6)-F(1, 2)-g)
        lo = (p+g)/a
        hi = (p+1-2*g)/a
        z = ceil(c*lo+2*g-1)
        theta = max(lo, (z+g)/c)
        assert lo <= theta <= hi and c*theta+(a*theta-p)+g-1 <= z <= c*theta-g
        kind = 2
    elif a >= 109 and h <= 15:
        b = a-1 if h % 6 in (0, 1, 2) else a+1
        theta = F(ceil(F(b, 6)), b)
        kind = 3
    else:
        return 0
    assert 0 < theta <= F(1, 2)
    assert elementary(theta.denominator, theta.numerator, a, c, alphabet)
    return kind


def boundaries(alphabet):
    counts = Counter()
    for a in [*range(1, 240), 1000, 10001, 10**18+1]:
        tests = {*range(a, a+26), 2*a, 3*a, 4*a-1, 4*a, 4*a+1, 10**20+5}
        for c in sorted(tests):
            counts[analytic(a, c, alphabet)] += 1
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("lengths 5 through 8", lower())
    for alphabet in [2, 3]:
        print("alphabet size", alphabet)
        print("residual cases by first denominator", leftover(alphabet))
        print("additional range checks, zero means residual", boundaries(alphabet))
