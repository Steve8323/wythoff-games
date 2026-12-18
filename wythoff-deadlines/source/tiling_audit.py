"""Independent recomputation in Z[phi] using rational-integer square roots and
forward sets of reachable tile boundaries. No original modules are loaded."""
from math import isqrt
from collections import defaultdict
from functools import lru_cache

@lru_cache(None)
def phi(b):
    """floor(b * golden ratio) for signed integer b."""
    k=isqrt(5*b*b)
    return (b+(k if b>=0 else -k-1))//2

def patterns(scale):
    # Rectangular binary words, enumerating all subsets of the seven offsets.
    answer=[((0,),(0,))]
    bins={(0,e) for e in range((-243*scale)//100,39*scale//100+1)}
    count=[0]*7
    for bits in range(1,128):
        t=bits.bit_length()
        x=[0]+[i for i in range(1,t+1) if bits>>(i-1)&1]
        y=sorted({v+i+1 for i,v in enumerate(x[:-1])}|{t})
        if len(y)!=len(x):continue
        count[t-1]+=1
        a,b=((5,-2) if t%2==0 else (2,-1) if t==3 else (-1,1))
        # i(1+phi)-1-y_i-(a+b phi) - (1293/1000)phi < 0.
        assert all(1000*(i-1-v-a)+phi(1000*(i-b)-1293)<0 for i,v in enumerate(y))
        if t%2==0:continue
        candidates=[]
        first=(scale*(38 if t==3 else 61))//100
        for e in range(first,130*scale//100+1):
            if all(100*(e+v*scale)<=130*scale+phi(100*i*scale) for i,v in enumerate(x)):
                candidates.append((len(answer),e))
        if candidates:
            answer.append((tuple(x),tuple(y)))
            bins.update(candidates)
    assert count==[0,2,2,6,10,22,42]
    return answer,bins

def audit(scale):
    blocks,states=patterns(scale)
    bybin=defaultdict(list)
    for st in states:bybin[st[1]].append(st)
    graph=set()
    for st in states:
        x=blocks[st[0]][0]
        for distance in range(x[-1]+1,x[-1]+6):
            b=st[1]+scale*distance+phi(-scale*len(x))
            for f in (b,b+1):
                graph.update((st,other,distance) for other in bybin[f])
    # A cover is a path through a DAG with nodes (prefix length, last state).
    # The initial tile may start to the left of the tested word.
    @lru_cache(None)
    def place(side,low,high,missing):
        parsed=[]
        for pos,entry in enumerate(missing):
            cand=[]
            for j,block in enumerate(blocks):
                pattern=block[1-side]
                for ix,val in enumerate(pattern):
                    origin=entry-val
                    if pos and ix:continue
                    inside=tuple(origin+y for y in pattern if low<=origin+y<=high)
                    if inside!=missing[pos:pos+len(inside)]:continue
                    R=1+low+pos-ix
                    cand.append((j,pos+len(inside),R,origin))
            parsed.append(cand)
        return parsed
    def admissible(word,e,side):
        low,high=min(word),max(word)
        miss=tuple(sorted(set(range(low,high+1)).difference(word)))
        if not miss:return True
        incoming=[set() for n in range(len(miss)+1)]
        for pos,candidates in enumerate(place(side,low,high,miss)):
            if pos and not incoming[pos]:continue
            for typ,k,r,dx in candidates:
                # Compute lower and upper possible bins from the two error endpoints.
                if side==0:
                    base=scale*(dx-r)
                    lower=base+phi(-scale*r-e-1)
                    upper=base+phi(-scale*r-e)
                else:
                    base=scale*dx
                    lower=base+e+1+phi(-scale*r-e-1)
                    upper=base+e+phi(-scale*r-e)
                for f in range(lower,upper+1):
                    st=(typ,f)
                    if st not in states:continue
                    if pos and incoming[pos].isdisjoint(before[st]):continue
                    if k==len(miss):return True
                    incoming[k].add(st)
        return False

    transcript=[]
    for step in range(10):
        packets=sum(j>0 for j,_ in states)
        transcript.append((len(states),len(graph)))
        print("scale",scale,"round",step,"states",len(states),"edges",len(graph),"nonordinary states",packets)
        assert all((0,e) in states for e in range(-scale,0))
        if packets==0:break
        before=defaultdict(set)
        for a,b,_ in graph:before[b].add(a)
        allowed=set()
        for a,b,t in graph:
            X,Y=blocks[a[0]]
            U,V=blocks[b[0]]
            upper=Y+tuple(z+len(X)+t for z in V)
            lower=X+tuple(v+t for v in U)
            if admissible(upper,a[1],1) and admissible(lower,a[1],0):
                allowed.add((a,b,t))
        sources={a for a,_,_ in allowed}
        sinks={b for _,b,_ in allowed}
        states=sources & sinks
        graph={(a,b,t) for a,b,t in allowed if a in states and b in states}
    assert packets==0
    if scale==100:
        assert transcript==[(1280,27008),(479,2451),(346,1370),(247,766),(194,548)]
    place.cache_clear()

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    for scale in [100,64]:audit(scale)
