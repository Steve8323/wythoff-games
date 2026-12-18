"""Exact solver for Wythoff moves on arbitrary subsets, with a final-spread rule.
No sorting of coordinate labels. Positive amount means active.
"""
from itertools import product
from functools import lru_cache,reduce
from operator import xor


def spread(xs):
    return max(xs)-min(xs)


def options(s,phi,pairs_only=False):
    for t in product(*(range(i+1) for i in s)):
        ix=[i for i in range(len(s)) if s[i]!=t[i]]
        if not ix or pairs_only and len(ix)>2:
            continue
        if len(ix)==1 or spread([s[i]-t[i] for i in ix])<phi(spread([t[i] for i in ix])):
            yield t


def mex(S):
    i=0
    while i in S:
        i+=1
    return i


class Sparse:
    def __init__(self,X,N,phi=lambda d:d+1,pairs_only=False):
        self.phi=phi
        self.pairs_only=pairs_only
        self.N=N
        self.pos={}
        self.inv={}
        for a in product(*(range(i+1) for i in X)):
            self.make(a)

    def value(self,a,b):
        assert 0<=b<=self.N
        return self.pos[a].get(b,sum(a)+b)

    def locate(self,a,t):
        if t in self.inv[a]:
            return self.inv[a][t]
        b=t-sum(a)
        if 0<=b<=self.N and b not in self.pos[a]:
            return b

    def forbidden(self,x,t):
        for a in product(*(range(i+1) for i in x)):
            if a==x:
                continue
            b=self.locate(a,t)
            if b is None:
                continue
            J=[i for i in range(len(x)) if a[i]<x[i]]
            r=[x[i]-a[i] for i in J]
            w=[a[i] for i in J]
            if len(J)==1 or (not self.pairs_only or len(J)==2) and spread(r)<self.phi(spread(w)):
                yield b,b,(a,b)
            if self.pairs_only and len(J)>1:
                continue
            cap=self.phi(spread(w+[b]))-1
            if spread(r)<=cap:
                yield b+max(1,max(r)-cap),b+min(r)+cap,(a,b)

    def ready(self,x,t,y):
        for i,j,_ in sorted(self.forbidden(x,t)):
            if y<i:
                break
            y=max(y,j+1)
        return y

    def make(self,x):
        S=sum(x)
        fwd,inv={},{}
        due={t:self.ready(x,t,0) for t in range(S)}
        while due:
            y,t=min((v,k) for k,v in due.items())
            if y>self.N:
                break
            fwd[y],inv[t]=t,y
            del due[t]
            for j,v in due.items():
                if v==y:
                    due[j]=self.ready(x,j,y+1)
            due[S+y]=self.ready(x,S+y,y+1)
        self.pos[x],self.inv[x]=fwd,inv

    def move(self,x,y,t=0):
        assert t<self.value(x,y)
        b=self.locate(x,t)
        if b is not None and b<y:
            return x+(b,)
        return next(a+(b,) for i,j,(a,b) in self.forbidden(x,t) if i<=y<=j)


def check():
    n=m=0
    for phi in [lambda d:1,lambda d:min(d+1,3),lambda d:d+1,lambda d:2*d+2,lambda d:d*d+1]:
        for pair in (True,False):
            for X,N in [((4,),9),((2,3),7),((1,2,2),6),((1,1,1,1),5),((1,1,1,1,1),4)]:
                R=Sparse(X,N,phi,pair)
                g={}
                for x in R.pos:
                    for y in range(N+1):
                        s=x+(y,)
                        opts=set(options(s,phi,pair))
                        g[s]=mex({g[t] for t in opts})
                        assert R.value(x,y)==g[s]
                        n+=1
                        for t in range(g[s]):
                            z=R.move(x,y,t)
                            assert z in opts and g[z]==t
                            m+=1
    print('variable-spread games, positions',n,'all lower-value replies',m)
    for x in [(1,2,2),(1,1,1,1,1)]:
        N=10**100
        R=Sparse(x,N)
        i=max(R.pos[x])
        print('fixed',x,'exceptions through 10^100',len(R.pos[x]),'G at 10^100 minus column',
              R.value(x,N)-N,'last exception',i,'there G =',R.value(x,i),'winning move',R.move(x,N))
        assert R.value(x,N)==N+sum(x)
        assert R.value(x,i)<i+sum(x)
        assert R.value(x,i+1)==i+1+sum(x)
        del R


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
