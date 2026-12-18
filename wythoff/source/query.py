"""Retrieve losing pairs by gap after checking a certified row. Python 3.10+."""
from math import isqrt
from functools import lru_cache
from pathlib import Path
from subprocess import check_output
import sys


def floorphi(n):
    assert n>=0
    return (n+isqrt(5*n*n))//2


def table(exe, family, name):
    k,w,m,X = {'single':(61,1,61,420000),'ones':(1,128,128,140000),
               'mixed':(13,13,13,20000)}[family]
    data = check_output([str(Path(exe).resolve()), str(k),str(w),str(m),str(X),name]).splitlines()
    key,D,c,_,h,_,s,width,ok=data[-2].decode().split()
    assert ok=='PASS' and key==name and data[-1].startswith(b'TABLE ')
    seed=list(map(int,data[-1].split()[1:]))
    assert len(seed)==int(D)+1 and seed.count(-1)==int(h)
    return seed, int(c), int(width), int(s)


def make(seed, c, width):
    # For n beyond the finite table, a(n) = n+t+c and
    # -1-width/16 < t-n/phi < width/16. Use an explicit stack.
    F=len(seed)-1
    memo={}
    radius=2+(width+15)//16
    assert F>10*radius
    def pair(d):
        assert d>=0
        def at(q):return seed[q] if q<=F else memo[q]
        stack=[d]
        while stack:
            n=stack.pop()
            if n<=F or n in memo:continue
            m=floorphi(n)-n
            lo=m-radius
            hi=m+radius+1
            assert 0<lo<hi<n
            missing=[j for j in range(lo,hi+1) if j>F and j not in memo]
            if missing:
                stack.append(n)
                stack.extend(missing)
                continue
            options=[t for t in range(lo,hi) if at(t)>=0 and at(t)<n+c<=at(t+1)]
            assert len(options)==1
            memo[n]=n+c+options[0]
        a=at(d)
        return None if a<0 else (a,a+d)
    return pair


if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions")
    exe,family,key,d=sys.argv[1:]
    seed,c,width,_=table(exe,family,key)
    print(make(seed,c,width)(int(d)))

