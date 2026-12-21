# Invariant chaos at every finite order

Zenodo: [10.5281/zenodo.25478571](https://doi.org/10.5281/zenodo.25478571)

[Read the paper](invariant.pdf) · [LaTeX source](invariant.tex) · [Reproduce the finite checks](#reproduce-the-finite-checks)

[Second edition, 19 December 2026](editions/v2/invariant.pdf) · [its source](editions/v2/invariant.tex) · [about this edition](editions/v2/README.md)

[Third edition, 21 December 2026](editions/v3/invariant.pdf) · [its source](editions/v3/invariant.tex) · [about this edition](editions/v3/README.md)

Start with one point. If a set is forward invariant, it must also contain
every later position of that point. Can we build a dense set like this
in which each finite group of distinct points spends long stretches
close together and long stretches far apart?

Take a continuous map on a compact metric space with at least two points.
Assume it has a fixed point and is exact, meaning each nonempty open set
eventually maps onto the whole space. Then the answer is yes. One set
works for every group size, with a common positive separation distance
for each size. For any given group and tolerance, the times of closeness
and the times of separation each have upper density one. They can occupy
almost all the time up to different observation dates.

## Results and where to find them

| Question | Conclusion | Proof |
| --- | --- | --- |
| Does exactness suffice? | With a fixed point, one dense invariant set works for distributional scrambling at every finite order. A surjective map with specification and a fixed point also suffices. | Appendices B–E |
| How far does mixing go? | For each finite r there is a two-sided binary subshift whose last order of mixing and last order of invariant scrambling at a common positive scale are both r. | Appendix F.1–F.3 |
| Can all orders of mixing and dense periodic points replace tracing? | An example has all these properties. Its distributional scales work to each bounded shift depth. No common scale survives on any infinite invariant set, even for pairs. | Appendix F.4–F.6 |
| What does failure of one-time separation imply? | All ergodic measures have a partial rigidity coefficient of at least the reciprocal of the number of pairs. Positive entropy gives a converse criterion for scrambling in the transitive fixed-point setting. | Appendix G |
| How many symbols must one read? | For triples the sharp window lengths are three on two symbols, two on three symbols and one on larger alphabets. At fixed q the leading term at order k is twice the base-q logarithm of k. | Appendix H |

All statements about Questions 3.16 and 3.21 refer to the definitions and
numbering of [Li, Lü and Xiao, arXiv:1801.10266v1](https://arxiv.org/abs/1801.10266v1).
The paper treats strict thresholds, the two conventions for specification and
the difference between a prescribed list of times and all of its translates.

## Reproduce the finite checks

Use Python 3.11 or later with assertions enabled and the standard library.
From this directory run

```sh
python -I -B verify.py
```

The verifier runs four programs in fresh interpreters and compares their
text with the [recorded outputs](outputs). All data are generated locally.

| Program | What it checks |
| --- | --- |
| [check_lags.py](check_lags.py) | Binary path counts, congruences and delayed witnesses |
| [check_columns.py](check_columns.py) | The short repetition rule in isolation, including a literal scanner and finite repairs |
| [check_changes.py](check_changes.py) | The long change rule, both rules together, periodic segments and the boundary error |
| [check_triples.py](check_triples.py) | The finite part of the proof for triples, cyclic witnesses and additional tests of the three infinite ranges |

Appendix H.4 gives complete pseudocode for the finite part needed by
Theorem 4.1. The other computations are checks of the proofs and examples.
[Scope of the finite checks](AUDIT.md) explains which parts of the argument
the programs address. The [SHA-256 manifest](SHA256SUMS) covers every other file in this release.

## Building the PDF

Run `pdflatex -no-shell-escape -halt-on-error invariant.tex` three times.
The source includes the TikZ diagrams and the bibliography.
