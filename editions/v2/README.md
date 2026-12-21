# Invariant chaos at every finite order

**Yitzchak Shmalo · second edition, 19 December 2026**

[Read the paper](invariant.pdf) · [LaTeX source](invariant.tex) · [Notation map](invariant.notation.json) · [First edition](../../invariant.pdf)

## Abstract

For a compact exact map with a fixed point, we construct a dense forward-invariant set that is distributionally scrambled at every finite order and uniformly mean chaotic. The same conclusion holds for a surjective map with specification. The separation constant can be chosen polynomially small in the order for Lipschitz maps. The main estimate separates an arbitrary finite list of time lags. Its observation window grows logarithmically in the number of lags and is independent of their size. Mixing alone can fail for triples. For every $r\ge2$ we give a binary subshift whose last order of mixing and last uniform order of invariant Li--Yorke scrambling are both $r$. A second example is mixing of every finite order and has dense periodic points. It has a dense set on which distributional scrambling is uniform at each order even after adjoining any bounded number of shifts. No infinite invariant set has a common distributional scale even for pairs. In these examples all invariant measures are rigid along a common sequence of times. We also give a positive-entropy criterion for invariant Li--Yorke scrambling at every order. In full shifts the sharp separation window for triples has length three on two symbols and two on three. For fixed alphabet size $q$ and order $k$ tending to infinity, the optimal length is $2\log_q k+O_q(\log\log k)$.

## This edition

The mathematics is that of the first edition. The paper is set in the traditional style, ends with a table of
notation linked to the sections and definitions, prints the full affiliation on the first page, and cites the
Math Brain paper by its DOI (10.5281/zenodo.24156239).

## Reproduction

Run `pdflatex invariant.tex` three times. Only standard LaTeX packages are used. The programs and recorded outputs in
the repository root reproduce the finite checks; the main README gives the commands.
