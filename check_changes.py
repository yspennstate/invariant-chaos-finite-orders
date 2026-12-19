"""Independent controls for the long test lists in Appendix F. Python 3.11+.
The scanner uses occupied coordinates, even for spacings of many digits.
"""
from collections import defaultdict
from itertools import product
from random import Random


def scan(s, r, n, q, length):
    # Return the existence of an all-distinct short test and the largest
    # number of changes in any 'length' consecutive steps of size q.
    word = defaultdict(int)
    for j in s:
        for h in range(n):
            word[j-h] |= 1 << h
    distinct = False
    if r is not None:
        for t in word:
            # At most one zero word in any all-distinct list.
            for start in (t, t-q):
                if len({word.get(start+j*q, 0) for j in range(r+1)}) == r+1:
                    distinct = True
                    break
            if distinct:
                break
    locations = defaultdict(list)
    for t in set(word) | {t-q for t in word}:
        if word.get(t, 0) != word.get(t+q, 0):
            index, lane = divmod(t, q)
            locations[lane].append(index)
    peak = 0
    for row in locations.values():
        row.sort()
        left = 0
        for right, pt in enumerate(row):
            while pt-row[left] >= length:
                left += 1
            peak = max(peak, right+1-left)
    return distinct, peak


def direct(s, r, n, q, length):
    if not s:
        return False, 0
    first = min(s)-length*q-(n-1)
    last = max(s)
    table = {i: tuple(i+h in s for h in range(n))
             for i in range(first, last+length*q+1)}
    distinct, peak = False, 0
    for i in range(first, last+1):
        series = [table[i+j*q] for j in range(length+1)]
        if r is not None and len(set(series[:r+1])) > r:
            distinct = True
        peak = max(peak, sum(a != b for a, b in zip(series, series[1:])))
    return distinct, peak


def scanner_control():
    count = 0
    for bits in product((0, 1), repeat=8):
        s = {i-5 for i, b in enumerate(bits) if b}
        for r in (2, 3, None):
            for n, q, length in [(1, 2, 6), (2, 3, 5), (3, 4, 4), (3, 5, 9)]:
                assert scan(s, r, n, q, length) == direct(s, r, n, q, length)
                count += 1
    return count


def scales(r, limit):
    q = 100
    for n in range(1, limit+1):
        m = n+2 if r is None else r
        length = m << (n+1)
        yield n, m, q, length
        q *= 100*(length+2*m+1)


def legal(s, r):
    span = max(s, default=0) - min(s, default=0)
    for n, m, q, length in scales(r, span.bit_length()+3):
        if q > span+n:
            return True
        distinct, peak = scan(s, r, n, q, length)
        if distinct or peak >= 2*m:
            return False
    raise AssertionError("unexpected growth")


def repair():
    rng = Random(680617)
    count = first = second = 0
    for r in range(2, 9):
        for n, m, q, length in list(scales(r, 6))[2:]:
            for trial in range(20):
                # A row of r nonzero, isolated words creates 2r changes.
                cols = [1+2*h for h in sorted(rng.sample(range(length//2), r))]
                local = {j: {0} | {x for x in (-8, -6, -4, 5, 7) if rng.randrange(2)}
                         for j in cols}
                assert all(legal(patch, r) for patch in local.values())
                s = {j*q+t for j in cols for t in local[j]}
                b, changes = scan(s, r, n, q, length)
                assert changes == 2*r and not legal(s, r)
                if not b:
                    second += 1
                # The first bad test may be anywhere. Extend each prescribed
                # column through the gap and then extend both ends.
                out = set()
                now = cols[0]
                for j in range(cols[0]-r, cols[-1]+r+1):
                    if j in local:
                        now = j
                    out.update(j*q+t for t in local[now])
                for j in cols:
                    assert {t for t in range(-9, 10) if j*q+t in out} == local[j]
                assert legal(out, r)
                assert scan(out, r, n, q, length)[1] <= r+1
                count += 1
            # Test the other direction with a short all-distinct failure.
            if (1 << n) > r:
                s = {j*q+h for j in range(r+1) for h in range(n) if j >> h & 1}
                b, changes = scan(s, r, n, q, length)
                assert b and changes <= 2*r-1 and not legal(s, r)
                first += 1
    return count, second, first


def boundaries():
    rng = Random(7634)
    copies = inserts = phases = 0
    for j, _, p, _ in list(scales(None, 7))[1:]:
        for half in (1, 2, 4, 9, 16):
            for _ in range(15):
                pattern = {u for u in range(-8, 9) if rng.randrange(2)}
                repeated = {t+p*a for a in range(-half, half+1) for t in pattern}
                assert legal(repeated, None)
                copies += 1
                start = p*10+rng.randint(-11, 11)
                trial = {start+p*a for a in range(2*half+1)}
                assert legal(pattern | trial, None)
                inserts += 1
        for k in range(2, 10):
            for h in (0, 1, 3, 17, min(4500, (p-1)//k-1)):
                assert p > k*(h+1)
                for _ in range(12):
                    # Distinct labels can repeat the same root.
                    labels = rng.sample(range(k*(h+1)), k)
                    shift = rng.randrange(p)
                    pulses = {(-a-shift) % p for a in labels}
                    assert len(pulses) == k
                    phases += 1
    return copies, inserts, phases


def sum_bound():
    # Check the finite-interval error on the worst local count computed
    # separately. Each change is a possible metric disagreement.
    count = 0
    for bits in product((0, 1), repeat=9):
        s = {i for i, x in enumerate(bits) if x}
        for n, q, length in [(1, 2, 3), (2, 4, 3), (3, 5, 4)]:
            _, peak = direct(s, None, n, q, length)
            for left in (-5, -1, 0, 3):
                for size in (1, 7, 16, 29):
                    hits = sum(any(((t+j in s) != (t+j+q in s)) for j in range(n))
                               for t in range(left, left+size))
                    assert 2*length*hits <= 2*size*peak+length*(length-1)*q
                    count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("literal scanner comparisons", scanner_control())
    print("repairs, long test alone, short test alone", repair())
    print("truncated periodic points, insertions, phase checks", boundaries())
    print("finite interval comparisons", sum_bound())
