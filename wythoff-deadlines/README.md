# XOR Wythoff

Steven Hou · December 18, 2026 · Conditional theorems

If all strict predecessors are ordered, a many-heap Wythoff list is eventually ordered when certified bound D₀ ≥ 4 and deadline B ≤ 15, or D₀ ≥ 3 and B ≤ 7.

[Paper](paper.md) · [PDF](paper.pdf) · [Website](https://stevehou.com/work/game-theory/2026-12-18/wythoff-deadlines) · [Code and data](source/) · [Suite index](https://github.com/Steve8323/game-theory-suite)

Run the following from this directory. See the paper for dependencies, optional checks and any additional proof steps.

```sh
cd source &&
python3 -BS wythoff/tiles.py &&
python3 -BS tiling_audit.py &&
python3 -BS chains.py &&
python3 -BS examples.py &&
python3 -BS wythoff/apply.py wythoff/early.txt
```

AI-assisted research preprint. Internal verification only. See the repository license for reuse.
