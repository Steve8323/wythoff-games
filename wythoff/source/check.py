"""Replay the fixed-prefix theorem with Python 3.10+ and a C++17 compiler."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import subprocess
import tempfile

from query import make, table

ROOT = Path(__file__).resolve().parent


def parse(key):
    return tuple(filter(None, map(int, key.split("."))))


@lru_cache(None)
def loses(heaps):
    """Literal game tree with symmetry and memoization. No gap test is used."""
    for take in product(*(range(i + 1) for i in heaps)):
        if not any(take):
            continue
        xor = 0
        for v in take:
            xor ^= v
        if xor and sum(v != 0 for v in take) != 1:
            continue
        target = tuple(sorted(a - b for a, b in zip(heaps, take) if a > b))
        if loses(target):
            return False
    return True


def read_rows(data, total):
    keys = {()}
    for p in range(1, total + 1):
        keys |= {k + (p,) * n for k in keys for n in range(1, 1 + (total - sum(k)) // p)}
    rows, counts = {}, Counter()
    for line in data.decode().splitlines():
        name, *fields = line.split()
        k = parse(name)
        assert k not in rows
        c, h, diag, s, F, x, top, diag0, n, h0, w, local, mod = map(int, fields[:13])
        assert 1 - diag - 2 * h == c and diag in (0, 1) and diag0 <= diag
        assert 2 <= s < F and F > 2 and x <= 60000 and h0 <= local <= h
        assert w == 19 or (sum(k) == total and w == 118)
        assert mod > 0 and 32 % mod == 0
        pairs = {tuple(map(int, item.split(","))) for item in fields[13:]}
        for i in range(len(k)):
            j = tuple(sorted(v - (r == i) for r, v in enumerate(k) if v > (r == i)))
            assert rows[j][0] - c >= 3
        counts.update(pairs=F + 1 - h, holes=h)
        counts[w] += 1
        rows[k] = (c, h, pairs)
    assert keys == set(rows)
    return rows, counts


def small_game(rows, total):
    checked = 0
    for k, (_, _, pairs) in rows.items():
        if len(k) > 3 or sum(k) > total:
            continue
        for x in range(10):
            for y in range(x, 13):
                assert loses(tuple(sorted(filter(None, k + (x, y))))) == ((x, y) in pairs)
                checked += 1
    return checked


def check_saved():
    rows, totals = read_rows((ROOT / "rows.txt").read_bytes(), 21)
    assert len(rows) == 3506 and sum(sum(k) == 21 for k in rows) == 792
    assert totals == {"pairs": 130056266, "holes": 190295, 19: 2717, 118: 789}
    assert small_game(rows, 8) == 3485
    seen = {k: r[:2] for k, r in rows.items()}
    for fname, limit in [("single", 61), ("ones", 128), ("mixed", 13)]:
        keys = set()
        for line in (ROOT / (fname + ".txt")).read_text().splitlines():
            key, F, c, _, h, _, s, w, status = line.split()
            k = parse(key)
            assert k not in keys and status == "PASS"
            assert (int(c), int(h)) == seen.setdefault(k, (int(c), int(h)))
            # The first lookup range beyond the table starts within the ordered window.
            n = int(F) + 1
            assert (isqrt(5 * n * n) - n) // 2 - 2 - (int(w) + 15) // 16 >= int(s)
            keys.add(k)
        if fname == "single":
            assert keys == {()} | {(x,) for x in range(1, limit + 1)}
        elif fname == "ones":
            assert keys == {(1,) * n for n in range(limit + 1)}
        else:
            assert keys == {k for k in rows if sum(k) <= limit}
    assert len(seen) == 3653
    print("Saved summaries agree on all overlaps, 3653 distinct prefixes, 3485 game-tree comparisons")
    return rows


def run(cmd, data=None):
    return subprocess.run(list(map(str, cmd)), cwd=ROOT, check=True, capture_output=True, input=data)


def check(path, full):
    saved = check_saved()
    for name in ("independent", "exact", "cover"):
        run(["c++", "-std=c++17", "-O2", name + ".cpp", "-o", path / name])
    result = run([path / "independent", 8, 60000])
    tiny, _ = read_rows(result.stdout, 8)
    assert len(tiny) == 67 and all(v == saved[k] for k, v in tiny.items())
    assert small_game(tiny, 8) == 3485
    print("Reconstructed the first 67 rows through x=60000 and matched legal play on the small box")
    exact = path / "exact"
    key = "1.1"
    seed, c, w, s = table(exact, "mixed", key)
    F = len(seed) - 1
    mark = F - 1000
    assert seed[s] + s < seed[mark]
    pair = make(seed[:mark+1], c, w)
    for d in range(mark + 1, F + 1):
        assert pair(d) == (seed[d], seed[d] + d)
    print("Reconstructed 1000 withheld entries for K=(1,1)")
    if full:
        result = run([path / "independent", 21, 60000])
        assert result.stdout == (ROOT / "rows.txt").read_bytes()
        assert result.stderr == (ROOT / "enumeration.log").read_bytes()
        print("All 3506 windows regenerated including every count")
        for name, args in [("single", [61, 1, 61, 420000]), ("ones", [1, 128, 128, 140000]),
                           ("mixed", [13, 13, 13, 20000])]:
            assert run([exact, *args]).stdout == (ROOT / (name + ".txt")).read_bytes()
            print("Regenerated", name)
        seed, c, w, s = table(exact, "single", "61")
        mark = len(seed) - 12001
        assert seed[s] + s < seed[mark]
        pair = make(seed[:mark+1], c, w)
        for d in range(mark + 1, len(seed)):
            assert pair(d) == (seed[d], seed[d] + d)
        assert pair(10**40) == (16180339887498948482045868343656381176754,
                                26180339887498948482045868343656381176754)
        print("Reconstructed 12000 withheld entries for K=(61) and the gap at 10^40")
    sweep = run([path / "cover"], data=(ROOT / "single.txt").read_bytes())
    assert sweep.stdout == (b"bounded through 820, first inconclusive k 821, phase shift -280, "
                            b"uncovered residue 363, modulus 1024\ncomplete earlier rows, residue-phase "
                            b"tests 329011328, breakpoint groups visited 438729\n")
    print(sweep.stdout.decode().strip())
    print("Full replay passed" if full else "Quick check passed. Use --full to regenerate all finite prefixes.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="rebuild all tables from scratch")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        check(Path(tmp), args.full)
