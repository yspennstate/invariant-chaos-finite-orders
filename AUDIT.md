# Proof audit

This is a self-audit for a research preprint pending human review.
The claims below identify the steps on which the arguments depend and
the limits of the computational evidence.

## Definitions and scope

1. **Invariance and order.** Invariance means forward inclusion.
   An order-k condition quantifies over k distinct points. A common
   scale can depend on k. Theorem 2.3 distinguishes this from scales
   that also depend on how many shifts of the generating set are used.
2. **Thresholds.** The separation test is strict. The bad event
   includes equality. In a shift with first mismatch at index j and
   distance b_j, distinct length-L windows guarantee distances at
   least b_(L−1), hence all smaller strict thresholds.
3. **Source convention.** Questions 3.16 and 3.21 and the comparison
   in Section 4.1 refer to [the first arXiv version](https://arxiv.org/abs/1801.10266v1).
   For absolute-time specification the constant map on an interval
   supplies the nonsurjective exception. Onto maps admit the required
   preimages. Exact maps use their own covering argument.

## Cantor sets and tracing

4. **Invariant labels.** One point may generate several elements of
   a tuple. The separation operation distinguishes every pair of
   labels consisting of a branch and a shift. An open condition with
   repeated indices is retained by intersecting the corresponding
   coordinate neighborhoods before taking closures.
5. **Taking limits.** Children have disjoint closures and shrinking
   diameters. Completeness produces one limit per branch. Future
   separation distinguishes every two shifted branch images, so each
   finite union used in the construction is a disjoint union of
   embedded Cantor sets. The return times tend to infinity.
6. **Overlapping edges.** A fixed displacement gives disjoint
   directed paths, even when the initial and translated blocks overlap.
   A path of s edges avoiding 01 has s+2 assignments. Independence
   is available across components. Two length-L intervals meet at
   most eight aligned or translated blocks for each other displacement.
   The local lemma is applied first to finite families.
7. **Rounding and delay.** For lag d take the ceiling of P/d. The
   multiple of d lies in [P,P+d), and the last intermediate point
   is less than P steps after the first. Align the endpoints using
   consecutive spacings. A long lag affects the horizon of the finite
   prescription but contributes no extra delay to the witness.
8. **Uniform continuity.** The contrapositive uses only finitely
   many forward iterates for each order. The Lipschitz bound uses an
   exponent logarithmic in that order. On a noncompact space uniform
   continuity and the stated tracing requirements remain hypotheses.
9. **Schedules.** The end of an interval is chosen after its wait
   is known. At each stage the wait must be negligible for finitely
   many denominators. Including g(N) = N controls the mean diameter.
   The converse to Lemma E.1 uses the entire set of bad times as a
   schedule whenever its lower relative count is positive.

## Mixing and rigidity

10. **Finite-order mixing.** Subsequence extraction makes each
    successive offset gap fixed or divergent. One dense orbit supplies
    disjoint finite segments for the groups with fixed internal gaps.
    Only the starts of the groups require multiple mixing.
11. **Localization of a failure.** One failed short test requires at
    least r nonzero words. A failed long test needs at least 2r changes,
    each nonzero word accounting for at most two. The spacing inequality
    allows each inserted support to touch at most one window. All r
    supports must therefore align, even for the long test alone.
12. **Repair.** Repeating the prescribed columns introduces at most
    r−1 changes in the interior and at most two at its ends. The bound
    r+1 ≤ 2r−1 includes r=2. Extra copies on both ends protect the
    short test. The estimates for neighboring scales use the full
    span of the longer list. A proof relying only on the shorter
    span would leave a gap here.
13. **Closure and periodicity.** For the all-orders example, finite
    truncations of periodic repetitions pass every test. At large
    scales the spacing is a multiple of the period. Two endpoints
    contribute at most four changes. An old finite support adds at
    most two for the single-segment insertion. This establishes
    membership in the closure and allows a wait independent of duration.
14. **Bounded shifts.** The phase assigned to a label is a multiple
    of h+1 plus a shift in [0,h]. The period exceeds k(h+1).
    Distinct phases have different length-period windows at every
    translate. Every finite tuple has a finite maximal shift.
15. **Failure of a common threshold.** Average the long change test
    over any N consecutive starts. Replacing the interval translated
    by j q_n costs at most j q_n. The resulting error is
    (B_n−1)q_n/(2N). Choose n for a proposed scale first and then
    send N to infinity. The pair consisting of a point and its
    q_n-th iterate obstructs every larger tuple containing it.
16. **Rigidity of measures.** The same integrated estimate works for
    every invariant probability at the same times. Continuous functions
    approximate indicators in L¹ for each fixed probability. The
    separate coefficient estimate in Appendix G is more general.
    Its diagonal argument extracts one weak limit and uses the two
    fixed marginals to handle all Borel sets along one subsequence.
17. **Entropy.** The argument using prediction works for a
    noninvertible map by passing to the stationary two-sided name
    process. When two long words overlap, repeating the available
    shorter prefix still predicts the second word using only its past.

## Sharp windows

18. **Necessary differences.** An orbit providing upper density one
    has arbitrarily long good runs. Moving past the largest offset
    allows a different starting time for each difference. Compactness
    then yields simultaneous window inequalities. This step explains
    the four-site obstruction on three symbols.
19. **Growth of the count.** With the lag and shorter prefix fixed,
    a last-window collision determines the suffix one letter at a
    time even for overlapping copies. The offset set in H.1 covers
    all differences through the square of the integer part of k/2.
20. **Small alphabets.** A three-point list has gaps a, c and a+c.
    Within one first-letter arc, each later letter cuts at most once.
    Half-open arcs justify equality in the circular distance test.
    Ranges I–III are proved analytically. The remaining 2,200 pairs
    are checked for each alphabet with integer arithmetic. For each
    accepted angle the program checks the actual cyclic word in both
    orders of the gaps over a full period. The last branch starting in
    zero in Figure 9 has children ending in 00 and 01. They repeat
    at lags one and three respectively.

## Computational evidence

| Check | Observed |
| --- | --- |
| Path probabilities and alignment searches | 44 and 35,904 |
| Starting times paired with lags | 104,364 |
| Short-test scanner comparisons, assignments and repairs | 3,936, 46,230 and 396 |
| Long-test scanner comparisons and joint repairs | 3,072 and 560 |
| Failures isolated to the long or short rule | 558 and 27 |
| Periodic truncations, inserted segments and phase tests | 450, 450 and 2,880 |
| Finite interval bounds | 24,576 |
| Surviving binary words at lengths 5 through 8 | 10, 6, 2, 0 |
| Largest first successful denominators | 31 on two symbols and 53 on three |

See the [recorded outputs](outputs) and [reproduction instructions](README.md).
The small finite remainder in H.4 is part of the proof. The independent
cyclic checks of its witnesses and the other numerical controls provide
cross-checks. Infinite statements depend on the mathematical arguments.
The checks do not constitute formal verification or peer review.
