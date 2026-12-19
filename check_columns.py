"""Exhaustive and seeded finite checks of the repeated-column construction.
All positions are integral, including negative ones. No simulation of limits.
Run with Python 3.11+ and assertions enabled.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from random import Random


def violations(support, r, base):
    # A bad test must touch at least one occupied site. Record the word at
    # every nonzero start. All missing starts have the all-zero word.
    if not support:
        return []
    span = max(support) - min(support)
    n = 1
    bad = []
    while base**n <= span + n:
        q = base**n
        word = defaultdict(int)
        for x in support:
            for k in range(n):
                word[x-k] |= 1 << k
        starts = {x-j*q for x in word for j in range(r+1)}
        for i in starts:
            w = [word.get(i+j*q, 0) for j in range(r+1)]
            if len(set(w)) == r+1:
                bad.append((n, i))
        n += 1
    # At larger scales at most one window can touch the whole support.
    return bad


def fill(r, positions):
    # Extend the boundary symbols and hold the last prescribed value
    # in the intervening gaps. Symbol zero always denotes the empty word.
    first, last = min(positions), max(positions)
    paint = {}
    a = positions[first]
    for j in range(first-r, last+r+1):
        a = positions.get(j, a)
        paint[j] = a
    return paint


def finite_strings():
    tested = 0
    for r in range(2, 8):
        for columns in combinations(range(r+1), r):
            for order in permutations(range(1, r+1)):
                given = dict(zip(columns, order))
                paint = fill(r, given)
                assert all(paint[j] == v for j, v in given.items())
                for i in range(min(paint)-r, max(paint)+1):
                    window = [paint.get(i+j, 0) for j in range(r+1)]
                    assert len(set(window)) <= r
                tested += 1
    return tested


def literal(support, r, base):
    if not support:
        return []
    x, y = min(support), max(support)
    bad = []
    n = 1
    while base**n <= y-x+n:
        q = base**n
        for i in range(x-r*q-n+1, y+1):
            blocks = [tuple(i+j*q+h in support for h in range(n)) for j in range(r+1)]
            if len(set(blocks)) == r+1:
                bad.append((n, i))
        n += 1
    return bad


def check_scanner():
    cases = 0
    for r in [2, 3, 4]:
        for width in [5, 8, 10]:
            for bits in range(1 << width):
                s = {i-4 for i in range(width) if (bits >> i) & 1}
                x = sorted(literal(s, r, 2))
                y = sorted(violations(s, r, 2))
                assert x == y
                cases += 1
    return cases


def exercise():
    rng = Random(31816)
    table = []
    base = 31
    n = 3
    q = base**n
    # The deliberately shorter spacings still satisfy the inequalities
    # at the tested scales. Adjacent scales are both relevant to the check.
    for r in range(2, 8):
        count = original_bad = 0
        for omit in range(r+1):
            columns = [u for u in range(r+1) if u != omit]
            for trial in range(12):
                labels = rng.sample(range(1, 8), r)
                rng.shuffle(labels)
                patches = {}
                centers = {}
                for c, label in zip(columns, labels):
                    jitter = rng.randrange(-2, 3)
                    # Realize the selected symbol at a common offset.
                    local = {h-jitter for h in range(n) if label >> h & 1}
                    if trial:
                        local.update(h-jitter for h in [-5, -4, 5, 6] if rng.getrandbits(1))
                    assert not violations(local, r, base)
                    centers[c] = c*q+jitter
                    patches[c] = local
                raw = {centers[c]+z for c in columns for z in patches[c]}
                alarms = violations(raw, r, base)
                assert (n, 0) in alarms
                original_bad += 1
                # Infer the alignment solely from a witnessed violation,
                # without assuming that the first bad window starts at 0.
                scale, start = sorted(alarms)[-1]
                assert scale == n
                taken = {}
                for j in range(r+1):
                    w = start+j*q
                    seen = [c for c in columns if any(w <= centers[c]+z < w+n for z in patches[c])]
                    if seen:
                        assert len(seen) == 1
                        taken[j] = seen[0]
                assert sorted(taken.values()) == columns
                paint = fill(r, taken)
                pair = {v: u for u, v in taken.items()}
                repaired = {centers[c]+z+(j-pair[c])*q
                            for j, c in paint.items() for z in patches[c]}
                for c in columns:
                    assert {x-centers[c] for x in repaired if abs(x-centers[c]) <= 10} == patches[c]
                assert not violations(repaired, r, base)
                count += 1
        table.append([r, original_bad, count])
    return table


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("scanner comparisons", check_scanner())
    print("symbol assignments", finite_strings())
    print("r, violating inputs, legal repairs")
    for row in exercise():
        print(*row)
