"""Finite necessary conditions for a recurring one-hole packet, D=3, B<=7.
All comparisons use outward integer bounds. No dependencies. See tiles.md.
"""
from itertools import combinations
from functools import lru_cache

# P/M < phi < (P+1)/M, directly verified by the defining polynomial.
M, P = 10**9, 1618033988
N = 100  # bin e means e <= N*E < e+1


def floors(a,b):
    """All possible floors of a+b*phi. a,b are integral."""
    return ((a*M + b*P + min(0,b))//M, (a*M + b*P + max(0,b))//M)


def all_blocks(t):
    for k in range(1,t+1):
        for inside in combinations(range(1,t),k-1):
            xs = (0,)+inside+(t,)
            ys = [x+i+1 for i,x in enumerate(xs[:-1])]
            if t not in ys:
                yield xs,tuple(sorted(ys+[t]))


def seed():
    assert P*P-P*M < M*M < (P+1)*(P+1)-(P+1)*M
    blocks = [((0,), (0,))]
    # On a sufficiently late tail, -2.43 < E < 1.30 everywhere.
    # At a singleton E<=2-phi+o(1). We enlarge to 0.39.
    active = {(0,e) for e in range(-243,40)}
    counts = []
    for t in range(1,8):
        lower = (5*M-2*(P+1) if t%2==0 else
                 2*M-(P+1) if t<=3 else P-M)
        count = 0
        for xs,ys in all_blocks(t):
            count += 1
            # (i*phi^2 - 1 - y - lower/M) / phi < 1.293
            for i,y in enumerate(ys):
                assert 1000*(i*(M+P+1)-(1+y)*M-lower) < 1293*P
            if t%2==0:
                continue
            begin = 38 if t==3 else 61
            # A start error in this bin must permit all later starts <1.30.
            stop = min(130-N*x+(N*i*(P+1))//M for i,x in enumerate(xs))
            if stop >= begin:
                active.update((len(blocks),e) for e in range(begin,stop+1))
                blocks.append((xs,ys))
        counts.append(count)
    print("Packet shapes tested for t=1..7",counts)
    return blocks,active


def successors(active,blocks):
    result = {}
    for a in active:
        u,e = a
        xs = blocks[u][0]
        result[a] = {}
        for gap in range(1,6):
            distance = xs[-1]+gap
            lo,_ = floors(e+N*distance,-N*len(xs))
            _,hi = floors(e+1+N*distance,-N*len(xs))
            for v in range(len(blocks)):
                for f in range(lo,hi+1):
                    b = (v,f)
                    if b in active:
                        assert b not in result[a]
                        result[a][b] = distance
    return result


def eliminate(blocks,active):
    edges = successors(active,blocks)

    @lru_cache(None)
    def fits(word,d):
        # Positions in the opposite list over this same closed interval.
        lo,hi = word[0],word[-1]
        need = tuple(v for v in range(lo,hi+1) if v not in word)
        ways = []
        for i,x in enumerate(need):
            row = []
            for j,block in enumerate(blocks):
                target = block[1-d]
                # Only the first tile can overhang the left edge.
                for k in range(len(target) if not i else 1):
                    dx = x-target[k]
                    if k and dx+target[k-1] >= lo:
                        continue
                    placed = tuple(dx+v for v in target[k:] if dx+v <= hi)
                    if placed != need[i:i+len(placed)]:
                        continue
                    row.append((j,i+len(placed),dx,1+lo+i-k))
            ways.append(row)
        return ways

    def cover(word,d,e):
        ways = fits(word,d)
        def search(i,last):
            if i==len(ways):
                return True
            for j,nxt,dx,r in ways[i]:
                # F = dx - r*(phi+1-d) - (phi-d)*E
                def bounds(b):
                    return floors(N*(dx-r*(1-d))+d*b,-N*r-b)
                low = bounds(e+1)[0]
                high = bounds(e)[1]
                for f in range(low,high+1):
                    a = (j,f)
                    if a in active and (last is None or a in edges[last]):
                        if search(nxt,a):
                            return True
            return False
        return search(0,None)

    for step in range(40):
        print("Round",step,"states",len(active),"edges",sum(len(edges[a]) for a in active))
        if all(u==0 for u,e in active):
            assert {(0,e) for e in range(-100,0)} <= active
            print("Only ordinary singletons survive, all classical bins retained")
            return
        # Simultaneous deletion. Both lists must have a complementary tiling.
        remaining = {a:{} for a in active}
        for a in active:
            u,e = a
            for b,distance in edges[a].items():
                v,_ = b
                for d in (0,1):
                    span = distance+d*len(blocks[u][0])
                    word = blocks[u][d]+tuple(span+y for y in blocks[v][d])
                    if not cover(word,d,e):
                        break
                else:
                    remaining[a][b] = distance
        live = {a for a in active if remaining[a]} & {b for a in active for b in remaining[a]}
        edges = {a:{b:l for b,l in remaining[a].items() if b in live} for a in live}
        active = live
    raise AssertionError("Inconclusive")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions")
    eliminate(*seed())
