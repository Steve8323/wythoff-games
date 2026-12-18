"""Exact finite replay of the seeded example in travelling.md. Python 3.8+."""
from math import isqrt

if not __debug__:
    raise SystemExit("Please enable assertions.")

def a(i):
    return (i+isqrt(5*i*i))//2

def hit(x,d):
    # Single heap, or total XOR zero with a unit taken from the fixed heap.
    if d and x==a(d)-1:
        return True
    for delta in (-1,1):
        gap=d+delta
        if not gap:
            continue   # The artificial predecessor omits zero.
        target=a(abs(gap))-1+max(0,-gap)
        i=x-target
        if i>=0 and i-(i^1)==delta:
            return True
    return False

limit=28000
occupied=set()
gaps=set()

def take(x,d):
    assert d not in gaps and x not in occupied and x+d not in occupied
    occupied.update((x,x+d))
    gaps.add(d)

for x,y in [(0,8),(1,6),(2,9),(3,4),(5,11),(7,10),(14,16),(19,19)]:
    take(x,y-x)
for j in range(10,316):
    take(a(j)-4,j)
seed=[317,321,316,322,319,325,320,318,323,324]
for j,d in enumerate(seed,316):
    take(a(j)-4,d)

assert set(range(326))-gaps=={4,9}
assert min(set(range(600))-occupied)==a(326)-4
for d in (4,9):
    assert all(hit(x,d) for x in (50,51))

# Symbolic construction, using signed one-place moves outside the two blocks.
err={}
perm={}
def put(i,e):
    assert i not in err
    err[i]=e

j=520
neutral={j+i:-1 for i in (-8,-7,-5,-3,-2)}
def propagate(neutral):
    out={}
    for i,e in neutral.items():
        put(i,e)
        assert (a(i)-a(i-1)==1 if e>0 else a(i)-a(i-1)==2)
        r=a(i)+(e>0)
        assert r not in out
        out[r]=-e
    return out

while j<=2*limit:
    t=a(j)
    assert 5*(8*j)**2 > (16*t+6-8*j)**2  # {phi*j}>3/8
    assert a(j+1)==t+1
    for r in (0,1,2,4,5):
        put(j+r,1)
    for r in range(7):
        perm[j+r]=j+(r+1)%7
    neutral=propagate(neutral)
    for r,e in enumerate([-1,-2,-1,-1,-1,-1,0,1,0,1],1):
        if e:
            put(t+r,e)
    neutral=propagate(neutral)
    j=j+t+2
    for r,e in ((-1,1),(7,1),(11,-1),(14,-1)):
        assert j+r not in neutral
        neutral[j+r]=e

# Direct greedy construction given only the prescribed finite seed.
front=326
holes={4,9}
x=0
fills=[]
for i in range(326,limit+1):
    while x in occupied:
        x+=1
    d=next((k for k in sorted(holes) if x+k not in occupied and not hit(x,k)),None)
    if d is None:
        d=front
        while hit(x,d) or x+d in occupied:
            holes.add(d)
            d+=1
        front=d+1
    else:
        fills.append((i,d))
        holes.remove(d)
    assert (x,d)==(a(i)-4+err.get(i,0),perm.get(i,i)),(i,x,d)
    take(x,d)

print("Last shifted rank",limit)
print("Fills (shifted rank, gap)",fills)
print("Holes at this cutoff",sorted(holes))

# Independent counts. The values below come from the greedy data above,
# already checked pair by pair against the prediction.
assert len(fills)==5
ranks=[d for i,d in fills]
assert all(c==3*b-a0+1 for a0,b,c in zip(ranks,ranks[1:],ranks[2:]))
assert all(i==d+6 for i,d in fills)
s=445
counts=[]
while a(s)<=limit+1:
    t=a(s)
    xx=[a(i)-4+err.get(i,0) for i in range(s,t)]
    yy=sorted(x+perm.get(i,i) for i,x in enumerate(xx,s))
    assert sorted(perm.get(i,i) for i in range(s,t))==list(range(s,t))
    diff=0
    ecount=0
    for i,(x,z) in enumerate(zip(xx,yy),s):
        diff+=abs(z-(a(i)+i-4))-abs(x-(a(i)-4))
        ecount+=int(x!=a(i)-4)
        # With shifted c=-4 every upper cut maps to the opposite lower cut.
        if a(t)<=limit+1:
            for v in range(min(z,a(i)+i-4)+1,max(z,a(i)+i-4)+1):
                j=v+4-i
                assert t<=j<a(t)
                ideal=a(j)-4
                actual=ideal+err.get(j,0)
                assert (actual<v<=ideal if z>a(i)+i-4 else ideal<v<=actual)
    generation=len(counts)
    assert ecount==5+4*(generation//2)+(8 if generation%2 else 5)
    assert diff==(0 if generation%2 else 4)
    counts.append((ecount,diff))
    s=t
print("Complete bands (wrong starts, change in total marks)",counts)
