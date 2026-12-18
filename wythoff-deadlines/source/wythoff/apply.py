"""Use certified offset and actual finite irreversible holes. Python 3.10+."""
import sys
from pathlib import Path
from collections import Counter
from math import isqrt
root=Path(__file__).resolve().parents[1]
def prefixes(total,least=1):
    if not total: yield ()
    for i in range(least,total+1):
        for tail in prefixes(total-i,i):yield (i,)+tail
def read_table(p):
    for line in Path(p).read_text().splitlines():
        k,F,c,margin,h,last,s,width,status=line.split()
        yield tuple(int(i) for i in k.split('.') if i!='0'),int(c),int(h),status

def margins(k,C):
    def remove(indices):
        return C[tuple(sorted(v-(i in indices) for i,v in enumerate(k) if v>(i in indices)))]
    p=min(remove((i,)) for i in range(len(k)))
    pair=min((remove((i,j)) for i in range(len(k)) for j in range(i)),default=None)
    return p,None if pair is None else pair-p

def deadline(D,G):
    # U >= phi*G + D - (2*phi+1)
    # k >= U - (U+G)/phi², integral; w >= phi*(phi*U+D-2phi)
    # M >= w + 1 + phi*(k-2)
    # Exact arithmetic in Z[phi], tuples (a,b)=a+b*phi.
    def ceil(a,b):
        if not b:return a
        return a+(b+(isqrt(5*b*b) if b>0 else -1-isqrt(5*b*b)))//2+1
    A,B=D-1,G-2
    k=max(1,ceil(B-A-2*G,A+G))
    w=ceil(A+B-2,A+2*B+D-2)
    return ceil(w+1,k-2)
def apply(path,limit=21):
    C={}
    for p in ['start20','extended20']:
        for k,c,h,status in read_table(root/'prior'/(p+'.txt')):
            if status=='PASS':
                assert C.setdefault(k,c)==c
    assert set(C)=={k for t in range(21) for k in prefixes(t)}
    seen=set()
    pending=[]
    counts=Counter()
    early=Counter()
    for k,c,h,status in read_table(path):
        if sum(k)!=limit:continue
        assert k not in seen
        seen.add(k)
        p,M=margins(k,C)
        delta=1-(c%2)
        D=p-1+delta+2*h
        if M is not None and D>=4 and M<deadline(D,2):
            counts['deadline']+=1
            early[status]+=1
        else:
            if M is not None and D>=3 and M<=7:
                counts['tile theorem']+=1
            else:
                counts['requires longer window in this test']+=1
            # Cross-check all these prefixes independently of the tile theorem.
            pending.append(k)
    assert seen==set(prefixes(limit))
    print("Total",limit,dict(counts))
    if limit==21:
        assert list(counts[k] for k in ("deadline","tile theorem","requires longer window in this test"))==[741,16,35]
    print("Earlier window statuses among 741 deadline successes",dict(sorted(early.items())))
    return pending

if __name__=="__main__":
    pending=apply(sys.argv[1])
    print("D=4,5,6 min slack",*[deadline(d,2)for d in (4,5,6)])
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_text(''.join(' '.join(map(str,k))+'\n' for k in pending))

