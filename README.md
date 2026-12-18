# Wythoff and subtraction games

End-Wythoff gap exceptions have smaller pile at most 300(L+R+1). Finite windows certify eventual gap order for 3,653 fixed-heap lists. Rare Grundy exceptions follow affine recurrences.

Steven Hou · December 18, 2026 · [Game Theory Suite](https://stevehou.com/work/game-theory/2026-12-18) · [All repositories](https://github.com/Steve8323/game-theory-suite) · [Research process](https://github.com/Steve8323/game-theory-suite/blob/main/method.md)

### [End-Wythoff on any row has only finitely many exceptions](end/paper.md)

In End-Wythoff with positive integer tolerance a, record gaps rise by a from a seed in each direction, and every exception has smaller pile at most 300(L+R+1).

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/end) · [PDF](end/paper.pdf) · [Source](end/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd end && cd source && python3 -BS check.py)
```

### [A finite test for eventual gap order in fixed-heap Wythoff](wythoff/paper.md)

For a finite reduction-closed family of fixed Wythoff heap lists, gaps eventually rise by one exactly when compatible finite windows pass a test. 3,653 lists pass.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/wythoff) · [PDF](wythoff/paper.pdf) · [Source](wythoff/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd wythoff && cd source && python3 -BS check.py)
```

### [A conditional deadline for skipped gaps in many-heap Wythoff](wythoff-deadlines/paper.md)

If all strict predecessors are ordered, a many-heap Wythoff list is eventually ordered when certified bound D₀ ≥ 4 and deadline B ≤ 15, or D₀ ≥ 3 and B ≤ 7.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/wythoff-deadlines) · [PDF](wythoff-deadlines/paper.pdf) · [Source](wythoff-deadlines/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd wythoff-deadlines && cd source && python3 -BS wythoff/tiles.py && python3 -BS tiling_audit.py && python3 -BS chains.py && python3 -BS examples.py && python3 -BS wythoff/apply.py wythoff/early.txt)
```

### [The losing heaps sit one below every other Fibonacci number](beatty/paper.md)

With lower Wythoff removals under label A, the complement under B, and the mover choosing the next label, A loses only at 0 and B loses exactly at heaps F(2j+1)−1 for j≥0.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/beatty) · [PDF](beatty/paper.pdf) · [Source](beatty/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd beatty && cd source && python3 -BS check.py)
```

### [Rare Grundy exceptions in Wythoff-type games follow affine recurrences](orbits/paper.md)

For threshold (q−1)d+c with integers q≥2, c≥1, the columns where a row's Grundy value differs from the stone total eventually follow finitely many affine recurrences.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/orbits) · [PDF](orbits/paper.pdf) · [Source](orbits/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd orbits && python3 -BS source/check.py && python3 -BS source/orbits.py && python3 -BS source/examples.py)
```

## Status

These are AI-assisted research preprints with internal checks. Each paper identifies earlier work and states the scope of its contribution. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Each paper gives its exact requirements. The commands given for each paper test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
