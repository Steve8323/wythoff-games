"""Use the same labelled-pile verifier for the two-pile examples."""
from fractions import Fraction
from check import Sparse
from orbits import cert


def third(y):
    if y in (6, 8, 10, 11):
        return {6: 0, 8: 2, 10: 1, 11: 13}[y]
    for base, first in ((9, 4), (21, 2)):
        q, r = divmod(y + 10, base)
        if not r and q >= first and not q & (q - 1):
            return (y + 10) // 2 - 7
    q, r = divmod(y + 6, 3)
    if not r and q >= 16 and not q & (q - 1) and q.bit_length() % 2:
        return (y + 6) // 4 - 3
    return y + 3


def verify():
    for q, c, expected in (
        (2, 1, (4, 8, 10, 15, 20, 24, 28, 31, 34, 40, 44, 46)),
        (3, 2, (4, 8, 12, 16, 20, 24)),
    ):
        rates = []
        for r, count in enumerate(expected, 1):
            k, p, seeds, weights = cert((r,), q, c)
            rate = Fraction(len(seeds), p)
            assert rate == Fraction(count, 4)
            rates.append(str(rate))
            if q == 2 and r == 12:
                assert p == 4 and weights.count(1) == 44 and weights.count(2) == 2
            if q == 2 and r == 3:
                assert (k, p) == (15, 2)
                rows = Sparse((3,), 2 ** (k + p))
                for y in range(3, 2 ** (k + p)):
                    assert rows.value((3,), y) == third(y)
                assert seeds == [
                    (36854, 18425, 30, 21), (42998, 21497, 30, 21),
                    (49146, 12285, 18, 9), (73718, 36857, 30, 21),
                    (86006, 43001, 30, 21),
                ]
                print("Row 3 formula and updates verified", seeds)
        print("q,c", q, c, "rates for rows 1 through", len(rates), rates)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    verify()
