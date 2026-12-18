"""Reproduce the article's worked thresholds from the finite tables."""
from pathlib import Path
from wythoff.apply import margins, read_table


def main():
    root = Path(__file__).resolve().parent
    early = {k: (c, h) for k, c, h, status in read_table(root / "wythoff/early.txt")}
    stable = {k: c for k, c, h, status in read_table(root / "prior/start20.txt") if status == "PASS"}
    for k, expected in [((1, 3, 8), (-77, 40, 1, 3, 3, 7)),
                        ((1, 12), (-74, 39, 1, 4, 4, 13)),
                        ((2, 15), (-105, 54, 0, 2, 4, 16))]:
        p, deadline = margins(k, stable)
        c0, h0 = early[k]
        diag0 = 1 - c0 % 2
        D0 = p - 1 + diag0 + 2 * h0
        D = p - stable[k]
        result = p, h0, diag0, D0, D, deadline
        assert result == expected
        print(k, "p, h0, diagonal, D0, D, B", result)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
