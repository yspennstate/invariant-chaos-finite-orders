# Invariant chaos at every finite order

**Yitzchak Shmalo · December 2026 · Research preprint pending human review**

[Read the paper](invariant.pdf) · [LaTeX source](invariant.tex) · [Proof audit](AUDIT.md)

How much separation can persist when a chaotic set must contain all forward
iterates of its points? On one orbit the question requires control of
arbitrarily placed offsets. The answer depends on whether separation must
occur once, through long intervals, or on a set of upper density one.

## Results and where to find them

| Question | Conclusion | Proof |
| --- | --- | --- |
| Does exactness suffice? | With a fixed point, one dense invariant set works for distributional scrambling at every finite order. Surjective specification also suffices. | Appendices B–E |
| How far does mixing go? | For each finite r there is a two-sided binary subshift whose last order of mixing and last order of invariant scrambling at a common positive scale are both r. | Appendix F.1–F.3 |
| Can all orders of mixing and dense periodic points replace tracing? | An example has all these properties. Its distributional scales work to each bounded shift depth. No common scale survives on any infinite invariant set, even for pairs. | Appendix F.4–F.6 |
| What does failure of one-time separation imply? | All ergodic measures have a partial rigidity coefficient of at least the reciprocal of the number of pairs. Positive entropy gives a converse criterion for scrambling in the transitive fixed-point setting. | Appendix G |
| How many symbols must one read? | For triples the sharp window lengths are three on two symbols, two on three symbols and one on larger alphabets. At fixed q the leading term at order k is twice the base-q logarithm of k. | Appendix H |

All statements about Questions 3.16 and 3.21 refer to the definitions and
numbering of [Li, Lü and Xiao, arXiv:1801.10266v1](https://arxiv.org/abs/1801.10266v1).
The paper treats strict thresholds, the two conventions for specification and
the difference between a prescribed list of times and all of its translates.
It makes no claim of priority.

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
The [SHA-256 manifest](SHA256SUMS) covers every other file in this release.

## Typesetting and status

Compile `invariant.tex` with pdfLaTeX three times, with shell escape disabled.
The ten diagrams are drawn in TikZ. The bibliography is part of the source.
Funding, affiliation, competing interests and the role of AI are declared
in the paper. OpenAI Codex developed the arguments, manuscript and programs
as part of the author's Math Brain project. Independent human review remains open.
