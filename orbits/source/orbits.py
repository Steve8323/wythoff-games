"""Certify repeated transitions in multi-pile rows using numerical boundary states."""
from check import Sparse,product
from fractions import Fraction


def cap(X,q,c):
    S=sum(X)
    M=sum(sum(a)**2+2*sum(a) for a in product(*(range(i+1) for i in X)))
    C=q*S+c+2
    D=(M+2)*(S+2)+C
    U=q*D+C
    return 8*(U+D+1)


def state(R,X,q,c,k):
    B=q**k
    L=cap(X,q,c)
    assert B>L and B<=R.N
    dates=[B,q*B]
    labels=[]
    flags=[]
    for x in R.pos:
        S=sum(x)
        missing=set(range(S))
        for y,t in R.pos[x].items():
            if y>=B:
                break
            missing.remove(t)
            missing.add(S+y)
        assert len(missing)==S
        for t in sorted(missing):
            labels.append(t)
            v=B
            for i,j,(a,b) in R.forbidden(x,t):
                if b<B and i<=B:
                    v=max(v,j+1)
            flags.append(v>B)
            if v>B:
                dates.append(v)
    rank={v:i for i,v in enumerate(sorted(set(labels)))}
    abstract=(tuple(rank[t] for t in labels),tuple(max(-1,t-B) for t in labels),tuple(flags),
              tuple(max(-L-1,min(L+1,a-b)) for i,a in enumerate(dates) for b in dates[:i]))
    return abstract,tuple(dates+labels)


def cert(X,q=2,c=1,pair=False,stop=64):
    R=Sparse(X,q**stop,lambda d:(q-1)*d+c,pair)
    cache={}
    for k in range(stop+1):
        if q**k<=cap(X,q,c):
            continue
        cache[k]=state(R,X,q,c,k)
        for p in range(1,(k-min(cache))//2+1):
            a=k-2*p
            Q=q**p
            (s,u),(h,v),(g,w)=[cache[i] for i in (a,a+p,k)]
            if s==h==g and all(l-Q*j==j-Q*i for i,j,l in zip(u,v,w)):
                def block(t):
                    return [(y,r) for y,r in R.pos[X].items() if q**t<=y<q**(t+p)]
                f,b=block(a),block(a+p)
                assert len(f)==len(b)
                seeds=[(y,t,j-Q*y,z-Q*t) for (y,t),(j,z) in zip(f,b)]
                weights=[]
                for y,t,d,e in seeds:
                    j=next(i for i in range(sum(X)+1) if (Q-1)*y+d==q**i*((Q-1)*t+e))
                    weights.append(j)
                assert sum(weights)==sum(X)*p
                for j in range(a+2*p,stop-p+1,p):
                    b=[(Q*y+d,Q*t+e) for (y,t),(_,_,d,e) in zip(b,seeds)]
                    assert b==block(j)
                return a,p,seeds,weights
    raise ValueError('no certificate within search limit')


def closed(x,y):
    def power(v,r,b):
        if v%r:
            return False
        z=v//r
        return z>=b and not z&(z-1)
    if x==2:
        if y==6:
            return 0
        if power(y+6,5,2) or power(y+6,6,4):
            return y//2-1
    elif x==3:
        if y in (6,10,14):
            return (14-y)//4
        if power(y+8,9,4) or power(y+8,11,4):
            return y//2-1
        if power(y+6,3,16) and ((y+6)//3).bit_length()%2:
            return (y+6)//4-3
    else:
        raise ValueError
    return x+y


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("enable assertions")
    for X,q,c,pair in [((1,1),2,1,False),((1,1,1),2,1,False),((1,2,2),2,1,False),
                        ((1,)*5,2,1,False),((1,)*5,2,1,True),((1,2,2),3,2,False)]:
        a,p,seeds,w=cert(X,q,c,pair)
        print(X,'pair only' if pair else 'any subset','q,c',q,c,'start',a,'period',p,
              'rate',Fraction(len(w),p),'weights',w)
        if X in [(1,1),(1,1,1)]:
            R=Sparse(X,2**(a+p))
            assert q==2 and p==len(X)-1 and a>=12
            for y in range(2**(a+p)):
                assert closed(len(X),y)==R.value(X,y)
            for y,t,d,e in seeds:
                assert ((d,e)==((2**p-1)*(4+2*len(X)-2),(2**p-1)*(2+len(X))) and t==y//2-1) or (
                    len(X)==3 and (d,e)==(18,9) and t==(y+6)//4-3)
            print(seeds)
