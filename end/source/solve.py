"""Generalized End-Wythoff for a fixed integer a >= 1, last move wins.
Positive pile sizes. Zero here is an absent end. No external modules needed.
"""
from functools import lru_cache
from bisect import bisect_left
from math import isqrt


class Table:
    def __init__(self,a,L,R):
        assert a>=1 and L>=0 and R>=0 and bool(L)==bool(R)
        self.a=a
        self.seed=(R,L)
        M=L+R
        self.error=12*(M+1)
        self.cut=300*(M+1)
        self.small=([0],[0])        # Record starts, for each orientation
        self.other=({}, {})         # Additional pairs as maps in original and reversed order
        self.memo={}
        used=(set(),set())
        special={(0,R),(L,0)}
        used[0].update((0,L))
        used[1].update((0,R))
        for s in range(1,self.cut+1):
            add=[]
            for b in (0,1):
                if s in used[b]:
                    continue
                for d in range(self.seed[b]):
                    if s+d in used[1-b]:
                        continue
                    x,y=(s+d,s) if b else (s,s+d)
                    if not any(u<x and v<y and abs(x-u-y+v)<a for u,v in special):
                        add.append((x,y,True))
                        break
                else:
                    v=s+self.seed[b]+a*len(self.small[b])
                    self.small[b].append(s)
                    add.append((v,s,False) if b else (s,v,False))
            for x,y,extra in set(add):
                assert x not in used[0] and y not in used[1]
                used[0].add(x)
                used[1].add(y)
                if extra:
                    special.add((x,y))
                    self.other[0][x]=y
                    self.other[1][y]=x
        self.extra=(sorted(self.other[0]),sorted(self.other[1]))

    def invbeta(self,t):
        a=self.a
        return ((a+2)*t-isqrt((a*a+4)*t*t)-1)//(2*a)

    def correction(self,b,t):
        return int(not self.seed[0] and t>0)-bisect_left(self.extra[b],t)

    def count(self,b,t):
        """Record lower endpoints in orientation b strictly below t."""
        if t<=self.cut+1:
            return bisect_left(self.small[b],t)
        # Evaluate the cross-count recursion with an explicit dependency stack.
        root=b,t
        stack=[root]
        while stack:
            b,t=stack[-1]
            if (b,t) in self.memo:
                stack.pop()
                continue
            j=1-b
            v=self.invbeta(t)
            lo=max(1,v-self.error)
            hi=v+self.error+2
            while lo<hi:
                mid=(lo+hi)//2
                u=t-self.seed[j]-self.a*mid
                if u<=self.cut+1:
                    w=bisect_left(self.small[j],u)
                elif (j,u) in self.memo:
                    w=self.memo[j,u]
                else:
                    stack.append((j,u))
                    break
                if w>mid:
                    lo=mid+1
                else:
                    hi=mid
            else:
                self.memo[b,t]=t+self.correction(b,t)-lo
                stack.pop()
        return self.memo[root]

    def mate(self,b,x):
        if x in self.other[b]:
            return self.other[b][x]
        v=self.count(b,x)
        if self.count(b,x+1)>v:
            return x+self.seed[b]+self.a*v
        i=x+self.correction(b,x)-v
        return x-self.seed[1-b]-self.a*i

    def pair(self,b,d):
        """Record of gap d in orientation b, or None if no such record."""
        i,t=divmod(d-self.seed[b],self.a)
        if i<0 or t:
            return None
        if i<len(self.small[b]):
            x=self.small[b][i]
        else:
            center=((2-self.a)*i+isqrt((self.a**2+4)*i*i))//2
            lo=max(0,center-2*self.error)
            hi=center+2*self.error+2
            while lo+1<hi:
                mid=(lo+hi)//2
                if self.count(b,mid)<=i:
                    lo=mid
                else:
                    hi=mid
            x=lo
        return (x+d,x) if b else (x,x+d)

    def opening(self,x,y):
        """For x,y positive. Return target endpoints or None for a loss."""
        assert x>0 and y>0
        t=self.mate(0,x)
        if t==y:
            return None
        if t<y:
            return x,t
        t=self.mate(1,y)
        if t<x:
            return t,y
        for u,v in self.other[0].items():
            if u<x and v<y and abs(x-u-y+v)<self.a:
                return u,v
        for b,d in enumerate((y-x,x-y)):
            i=(d-self.seed[b])//self.a
            for k in (i,i+1):
                if k>=0:
                    u,v=self.pair(b,self.seed[b]+self.a*k)
                    if u<x and v<y and abs(x-u-y+v)<self.a:
                        return u,v
        raise AssertionError((x,y,self.a,self.seed))


def table(a,K):
    """Table for endpoints outside positive interior K. Bottom-up on subintervals."""
    prev={None:Table(a,0,0)}
    for n in range(1,len(K)+1):
        current={}
        for i in range(len(K)-n+1):
            left=prev[None if n==1 else i]
            right=prev[None if n==1 else i+1]
            L=left.mate(1,K[i+n-1])
            R=right.mate(0,K[i])
            current[i]=Table(a,L,R)
        prev=current
    return prev[0 if K else None]


def move(a,heaps):
    """Return a winning position to leave the opponent or None on a losing start."""
    s=tuple(x for x in heaps if x)
    if not s:
        return None
    if len(s)==1:
        return ()
    v=table(a,s[1:-1]).opening(s[0],s[-1])
    if v is not None:
        return tuple(z for z in ((v[0],)+s[1:-1]+(v[1],)) if z)
