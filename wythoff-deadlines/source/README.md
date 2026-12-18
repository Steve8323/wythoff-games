# Wythoff deadlines and recurrence

This directory contains the proofs, the original search and verification code, and an internal check of the main arguments. Proofs and arithmetic together support the results. The programs do not verify the infinite arguments.

## Reading the proof

- [The two criteria](wythoff/README.md) use [the exact offset argument](prior/background/theorem.md), [the predecessor estimates in §6](prior/dense.md) and the [reflection of integer cuts](prior/wythoff/periodicity.md).
- [The main deadline calculation](wythoff/deadline.md) gives the stronger numerical test used in classification. Its general proof through formula (7) requires the one-hole result in the second half of [the chain paper](wythoff/origin.md). The full threshold 15 also uses [the two-hole analysis](wythoff/two.md) and [the margin-four argument](wythoff/four.md).
- [The margin-three proof](wythoff/tiles.md) includes an exhaustive finite elimination. [A separate implementation](tiling_audit.py) checks it on two grids.
- [The growth trichotomy](wythoff/fast.md) requires actual margin three and bounded displacement, with all strict predecessors ordered. It uses the first half of [the chain paper](wythoff/origin.md) and [the rate calculation](prior/cycles.md). [Earlier lemmas and test data](prior/README.md) supply the remaining dependencies.
- The [deadline review](deadline-review.md), [packet review](packet-review.md) and [growth review](growth.md) record internal AI-assisted proof checks and clarifications. Read the two justifications on displacement and the right endpoint of a reflected interval in the deadline review along with the original arguments. Paths in these notes refer to this source directory. These notes do not constitute external peer review.

## Reproduction

Use Python 3.10 or later with assertions enabled and no third-party modules. From this directory the following quick checks test the two packet calculations, local arithmetic, examples and classification using the supplied tables.

```sh
python3 -BS wythoff/tiles.py
python3 -BS tiling_audit.py
python3 -BS chains.py
python3 -BS examples.py
python3 -BS wythoff/apply.py wythoff/early.txt
```

To regenerate the underlying tables, use a C++17 compiler available as `c++`. The replay runs serially in a temporary directory. It compares each regenerated table to the saved copy. The script begins with an artificial initial condition used as a control. The genuine-game results start at the next heading.

```sh
python3 -BS replay.py
```

The [expected transcript](expected.txt) contains the recorded output through the last certificate, before the final success line. The [table guide](wythoff/README.md) explains the fields of the early rows and the longer certificates. The main proof uses only omissions with an entire cycle of witnesses. Its counts never assume provisional omissions are permanent.
