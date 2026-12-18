from solve import *
from itertools import product


def options(a,s):
    if len(s)==1:
        yield from ((j,) if j else () for j in range(s[0]))
    elif len(s)>=2:
        for i in range(s[0]+1):
            for j in range(s[-1]+1):
                if (i or j) and (not i*j or abs(i-j)<a):
                    yield tuple(x for x in (s[0]-i,)+s[1:-1]+(s[-1]-j,) if x)


@lru_cache(None)
def cold(a,s):
    return not any(cold(a,t) for t in options(a,s))


def run():
    total=wins=0
    for a in (1,2,3,4):
        for K in [(),(1,),(2,),(3,),(1,2),(2,1),(1,4),(2,3),(1,2,1),(1,1,2,1)]:
            P=table(a,K)
            for x,y in product(range(1,8),repeat=2):
                s=(x,)+K+(y,)
                v=P.opening(x,y)
                assert cold(a,s)==(v is None)
                total+=1
                if v is not None:
                    t=tuple(j for j in (v[0],)+K+(v[1],) if j)
                    assert t in set(options(a,s)) and cold(a,t)
                    wins+=1
        cold.cache_clear()
    print('direct end-game starts',total,'winning moves',wins)
    for a,K in [(1,(1,4)),(2,(1,4)),(3,(3,)),(4,())]:
        P=table(a,K)
        for b in [0,1]:
            for x in [P.cut+1,P.cut+2,2*P.cut,10**30+3,10**50+7]:
                P.memo.clear()
                y=P.mate(b,x)
                assert P.mate(1-b,y)==x
                d=abs(x-y)
                r=b if x<y else 1-b
                assert P.pair(r,d)==(min(x,y),max(x,y))[::1-2*r]
        P.memo.clear()
        print('a',a,'interior',K,'boundary L,R',P.seed[::-1],
              'at 10^50+7 mate',P.mate(0,10**50+7))
    # Independent full row through a finite interval beyond the theorem cutoff.
    for a,L,R in [(1,2,3),(2,3,1),(4,1,1)]:
        P=Table(a,L,R)
        pairs=[(L,0),(0,R)]
        for x in range(1,P.cut+31):
            if x==L:
                continue
            # Union forbidden singletons and integer intervals in this entire row.
            blocks=[]
            for u,v in pairs:
                if u<x:
                    blocks.append((v,v))
                    blocks.append((max(v+1,v+x-u-a+1),v+x-u+a-1))
            y=1
            for lo,hi in sorted(blocks):
                if y<lo:
                    break
                y=max(y,hi+1)
            assert y==P.mate(0,x)
            pairs.append((x,y))
        print('independent axis sweep',a,L,R,'through',P.cut+30)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    run()
