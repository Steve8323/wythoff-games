# Wythoff and subtraction games

Endpoint strategies, fixed-heap gap certificates, conditional return bounds, complementary subtraction and geometric exceptions.

Steven Hou · December 18, 2026 · [Game Theory Suite](https://stevehou.com/work/game-theory/2026-12-18) · [All repositories](https://github.com/Steve8323/game-theory-suite) · [Research process](https://github.com/Steve8323/game-theory-suite/blob/main/method.md)

### [Generalized End-Wythoff on any finite row](end/paper.md)

For any fixed tolerance, a pair of growing gap sequences and finitely many exceptions determine optimal play on every finite row of heaps.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/end) · [PDF](end/paper.pdf) · [Source](end/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd end && cd source && python3 -BS check.py)
```

### [When the gaps in Wythoff’s game settle down](wythoff/paper.md)

A finite test certifies 3,653 lists of fixed heaps with the last two heaps unrestricted. A separate error bound allows any number of fixed heaps with at most 820 tokens each.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/wythoff) · [PDF](wythoff/paper.pdf) · [Source](wythoff/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd wythoff && cd source && python3 -BS check.py)
```

### [When a skipped Wythoff gap has to return](wythoff-deadlines/paper.md)

Two explicit inequalities exclude persistent failures under hypotheses on earlier positions. The unrestricted conjecture remains open.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/wythoff-deadlines) · [PDF](wythoff-deadlines/paper.pdf) · [Source](wythoff-deadlines/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd wythoff-deadlines && cd source && python3 -BS wythoff/tiles.py && python3 -BS tiling_audit.py && python3 -BS chains.py && python3 -BS examples.py && python3 -BS wythoff/apply.py wythoff/early.txt)
```

### [Fibonacci losses in complementary subtraction](beatty/paper.md)

Switch between the lower Wythoff sequence and its complement. The losing heap sizes for the complement are one below odd-indexed Fibonacci numbers.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/beatty) · [PDF](beatty/paper.pdf) · [Source](beatty/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd beatty && cd source && python3 -BS check.py)
```

### [Geometric exceptions in Wythoff-type games](orbits/paper.md)

For a family of linear thresholds the exceptional entries in a fixed row eventually follow finitely many affine rules.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/orbits) · [PDF](orbits/paper.pdf) · [Source](orbits/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd orbits && python3 -BS source/check.py && python3 -BS source/orbits.py && python3 -BS source/examples.py)
```

These are AI-assisted research preprints with internal checks. The papers identify earlier work and state the scope of the contributions. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Individual papers give the exact requirements. Commands above test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
