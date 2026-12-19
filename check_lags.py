"""Finite checks for separated offsets. Standard library only.
Run with Python 3.11+ and assertions enabled.
"""
from math import ceil, log, prod
from random import Random
from collections import Counter


def test_probabilities():
    seen = 0
    for length in range(1, 9):
        for step in range(1, length+2):
            edges = Counter(x % step for x in range(length))
            predicted = prod(s+2 for s in edges.values())
            unused = length+step - (length+len(edges))
            predicted *= 2**unused
            mask = (1 << length)-1
            observed = sum((~x & (x >> step) & mask) == 0
                           for x in range(1 << (length+step)))
            assert observed == predicted
            assert observed * 4**length <= 3**length * 2**(length+step)
            seen += 1
    return seen


def align(m, d):
    period = m*(m+1)
    a = (period+d-1)//d
    b = a*d
    u = m*(b % (m+1))
    shift, v = divmod(u+b, period)
    assert shift >= 1 and u % m == v % (m+1) == 0
    assert 0 <= u < period and 0 <= v < period
    assert v+shift*period-u == a*d and (a-1)*d < period
    return a, u, shift


def test_coordinates():
    checked = 0
    for gap in range(1, 33):
        p = gap*(gap+1)
        for d in range(1, 3*p+1):
            a, u, r = align(gap, d)
            candidates = [x for x in range(0, p, gap) if (x+a*d) % (gap+1) == 0]
            assert candidates == [u]
            checked += 1
    return checked


def trace(gap, differences, blocks, rng):
    p = gap*(gap+1)
    m = len(differences)
    length = ceil(log(24*m)/log(4/3))
    assert 24*m * 3**length <= 4**length
    assert 24*m * 3**(length-1) > 4**(length-1)
    constraints = {d: align(gap, d) for d in differences}
    shifts = sorted({r for _, _, r in constraints.values()})
    size = blocks*length + max(shifts)
    cells = list(range(0, blocks*length, length))
    events = [(j, r) for j in cells for r in shifts]
    # This search just supplies examples for a finite grid. The proof
    # does not depend on a randomized algorithm or a time limit.
    for _ in range(10000):
        label = [rng.randrange(2) for _ in range(size)]
        if all(any(label[i] == 0 and label[i+r] == 1
                   for i in range(j, j+length)) for j, r in events):
            break
    else:
        raise RuntimeError("No sample obtained")
    counts = Counter()
    slots = {}
    for i, bit in enumerate(label):
        for t in range(i*p, (i+1)*p, gap+bit):
            slots[t] = bit
    ordered = sorted(slots)
    assert all(t-s >= gap for s, t in zip(ordered, ordered[1:]))
    word = [slots.get(i, 0) for i in range(size*p)]
    width = (2*length+1)*p
    maximum = 0
    for d in differences:
        a, u, r = constraints[d]
        for j in cells:
            z = next(i for i in range(j, j+length)
                     if label[i] == 0 and label[i+r] == 1)
            start = z*p+u
            assert word[start] == 0 and word[start+a*d] == 1
            delay = next(h*d for h in range(a)
                         if word[start+h*d] != word[start+(h+1)*d])
            assert delay < p
            counts["pairs"] += 1
        # Direct calendar check for every start before the final block.
        stop = (blocks-1)*length*p
        unequal = [i for i in range(len(word)-d) if word[i] != word[i+d]]
        k = 0
        for t in range(stop):
            while unequal[k] < t:
                k += 1
            delta = unequal[k]-t
            assert 0 <= delta < width
            maximum = max(maximum, delta)
        counts["starts"] += stop
    return [gap, m, max(differences), length, width, maximum, counts["pairs"], counts["starts"]]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("probabilities", test_probabilities())
    print("coordinates", test_coordinates())
    print("gap, lags, largest lag, L, bound, max observed delay, witnesses, starts")
    for gap, lags in [(1, [1]), (2, [1, 2, 7, 11, 13]),
                      (3, list(range(1, 26))), (4, [1, 7, 16, 81, 411, 2003]),
                      (5, [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377])]:
        print(*trace(gap, lags, 7, Random(4242+gap)))
