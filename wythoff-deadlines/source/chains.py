"""Independent arithmetic and complementary-list checks for fast.md."""
from math import isqrt
def a(n):
    assert n>=0
    return (n+isqrt(5*n*n))//2
def b(n):return n+a(n)
def candidates(n):
    collision={2+b(i) for i in range(n+1)}
    pairs=[(r,1+a(r)) for r in range(1,n+1) if (1+a(r))%2==0 and 1+a(r) not in collision]
    predicted=[(2*m+a(2*m)+1,2*(a(2*m)+m+1)) for m in range(1,n+1) if 2*m+a(2*m)+1<=n]
    assert pairs==predicted and len(pairs)==782
    print("Admissible even collision-free delays through rank",n,len(pairs))
    return pairs
def chain():
    for j in range(1,100000):
        d=j+1
        jp=b(j)+2
        if a(d)-a(j)==2:
            assert a(a(d))+1==jp+1==b(d)
        else:assert a(a(d)+1)==jp+1==b(d)+1
        assert a(jp)==j+2*a(j)+3
        assert (a(jp+1)-a(jp))==(a(d)-a(j))
    print("Phase and error propagation identities at 99999 indices")
def profile(k,m):
    ys=set()
    u=[]
    count=0
    for i in range(m+1):
        count+=i+1 in ys
        x=2*i+1-count
        y=x+(0 if i==k else i+int(i<k))
        assert y>i+1 and y not in ys
        ys.add(y)
        assert a(i)<=x<=1+a(i)
        if i<=k:assert x==1+a(i)
        u.append(x)
    # Rebuild both complements directly, using only a cutoff where no
    # ungenerated upper can interfere.
    N=u[m-1]+3
    assert 2*m>N
    v=[q for q in range(N+1) if q not in ys]
    z={q+i+1 for i,q in enumerate(v)}
    lower=[q for q in range(N+1) if q not in z]
    assert lower[:2]==[0,2]
    assert [q-3 for q in lower[2:]]==u[:m]
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    pairs=candidates(4096)
    chain()
    for r,t in pairs[:64]:profile(r,1024)
    profile(10**9,1024)
    print("Comparison profiles checked 65 x 1024 entries")

