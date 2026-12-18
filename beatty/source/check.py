"""Exact Muller-twist complementary subtraction. Python 3.9+."""
from math import isqrt


def mex(items):
    x = 0
    while x in items:
        x += 1
    return x


def direct(N, inside):
    """Literal game tree recurrence, no residue compression."""
    heaps = [(0, 0)]
    for n in range(1, N+1):
        opts = [set(), set()]
        for j, pair in enumerate(heaps):
            opts[int(not inside(n-j))].update(pair)
        heaps.append(tuple(map(mex, opts)))
    return heaps


def floor_alpha(i):
    if i < 0:
        return -1-floor_alpha(-i)
    return (isqrt(5*i*i)-i)//2


def less(i, j):
    """Exact comparison {i alpha} < {j alpha}."""
    return floor_alpha(i-j) < floor_alpha(i)-floor_alpha(j)


def golden(n):
    return floor_alpha(n+1) > floor_alpha(n)


def odd_fib(N):
    """Odd-index Fibonacci numbers through N."""
    a, b = 1, 1
    while a <= N:
        yield a
        a, b = a+b, a+2*b


def winning(n, side):
    """Return (remaining heap, next side) or None. 0 means S and 1 its complement."""
    if n == 0:
        return None
    if golden(n) == (side == 0):
        return 0, 0
    if side == 0:
        return 1, 1
    for u in odd_fib(n):
        if less(u, n+1):
            return u-1, 1
    return None


def certificate(values, K):
    """Certify which shifted record sets generate later B-occurrences.
    Angles are stored by integer index, with exact comparison via less().
    """
    T = len(values)-1
    arcs = []
    for k in range(K+1):
        aa = [n for n,(a,b) in enumerate(values) if a == k]
        bb = [n for n,(a,b) in enumerate(values) if b == k]
        p, last = aa[0], aa[-1]
        assert min(bb) >= p
        L, U = last-p, 1
        intervals = [(L,1)]
        for n in bb:
            if n == p:
                continue
            i = n-p+1
            assert less(i,1) and less(i,i-1)
            if less(i,U):
                U = i
            remaining = []
            for l,r in intervals:
                if not less(l,i-1) or not less(i,r):
                    remaining.append((l,r))
                    continue
                if less(l,i):
                    remaining.append((l,i))
                if less(i-1,r):
                    remaining.append((i-1,r))
            intervals = remaining
        assert not less(L+2,U), ("possible future A", k)
        for l,r in intervals:
            assert less(l,r) and not less(l-1,r), ("wide", k)
            arcs.append((k,p+l,r-l))
    # Each absolute left endpoint has the form {(q-1) alpha}.
    sets = []
    seen = set()
    for k,q,w in arcs:
        for j,s,v in arcs:
            if q != s:
                assert not less(s-q,w), ("overlap",k,q,j,s)
        layer = 1 if q in seen else 0
        assert (q,layer) not in seen
        seen.update((q,(q,layer)))
        best = [1, None]
        for i in range(2,T-q+2):
            level = int(not less(i,best[0]))
            if best[level] is None or less(i,best[level]):
                best[level] = i
        assert w == best[layer], ("phase not synced",k,q,w,best)
        sets.append((k,q,layer+1))
    return sets


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    N = 1100
    # Enumerate the permitted removals by their definition instead of
    # using the rotation test inside the game-tree calculation.
    removals = {(i + isqrt(5*i*i))//2 for i in range(1, N+1)}
    assert all(golden(t) == (t in removals) for t in range(1, N+1))
    data = direct(N, removals.__contains__)
    losses = {i-1 for i in odd_fib(N+1)}
    assert losses == {n for n, (_, b) in enumerate(data) if not b}
    assert {0} == {n for n, (a, _) in enumerate(data) if not a}
    print("Legal responses and losing heaps for both labels through", N)
    for n,pair in enumerate(data):
        for side,g in enumerate(pair):
            reply = winning(n,side)
            assert bool(reply) == bool(g)
            if reply:
                m,j = reply
                assert 0 <= m < n and golden(n-m) == (side==0) and not data[m][j]
    print("golden cold B", [n for n,(a,b) in enumerate(data) if b == 0])
    T = 400
    arcs = certificate(data[:T+1],30)
    assert len(arcs) == len({q for _, q, _ in arcs}) == 33
    assert [q for k, q, _ in arcs if k == 26] == [61, 65]
    assert [q for k, q, _ in arcs if k == 28] == [70, 74]
    print("tail certificates",len(arcs),"through layer 30",arcs)
    for k in range(31):
        expected = set()
        for j,q,level in arcs:
            if j == k:
                assert level == 1
                expected.update(q+u-1 for u in odd_fib(N-q+1) if q+u-1 > T)
        assert all(a!=k for a,b in data[T+1:])
        assert expected == {n for n,(a,b) in enumerate(data) if b==k and n>T}
    print("Heaps 401 through 1100 match the 31 predicted layers")
    print("PASS")
