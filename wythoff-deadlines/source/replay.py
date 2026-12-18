"""Local, serial, exact finite checks. Use python3 -BS replay.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
if not __debug__:
    raise SystemExit("Enable assertions")
base = Path(__file__).resolve().parent

def run(*cmd,stdin=None):
    r = subprocess.run(cmd,cwd=base,capture_output=True,input=stdin)
    if r.returncode:
        raise RuntimeError((cmd,r.returncode,r.stdout[-500:],r.stderr[-500:]))
    return r.stdout

def report(*args):
    print(*args,flush=True)

def check(data,name,n):
    assert data == (base/name).read_bytes() and len(data.splitlines())==n
    return data.splitlines()

def key(row):
    return row.split()[0].replace(b".",b" ")

def main():
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        def compile(path,name,level="-O2"):
            run("c++",level,"-std=c++17",path,"-o",tmp/name)
        def extended(request,x,name,n):
            result=check(run(tmp/"extend",str(x),stdin=request),name,n)
            assert all(r.endswith(b" PASS") for r in result)
            assert set(request.splitlines())<={key(r) for r in result}
        report("Wythoff. Artificial boundary example only")
        report(run(sys.executable,"-BS","prior/wythoff/travelling.py").decode().strip())
        report("Genuine game. One-hole theorem and prefix certificates")
        report(run(sys.executable,"-BS","wythoff/tiles.py").decode().strip())
        compile("prior/background/exact.cpp","exact")
        compile("wythoff/extend.cpp","extend")
        table=run(tmp/"exact","20","20","20","20000")
        rows=check(table,"prior/start20.txt",2714)
        check(b"".join(table.splitlines(True)[:373]),"prior/background/mixed.txt",373)
        pending={key(r) for r in rows if not r.endswith(b" PASS")}
        request=(base/"prior/extend.txt").read_bytes()
        assert len(pending)==3 and pending==set(request.splitlines())
        extended(request,60000,"prior/extended20.txt",310)
        report("2714 ordered prefixes through total 20, earlier 373 match, 3 needed longer windows")
        check(run(tmp/"exact","21","21","21","2000"),"wythoff/early.txt",3506)
        report(run(sys.executable,"-BS","wythoff/apply.py","wythoff/early.txt",tmp/"resid").decode().strip())
        request=(tmp/"resid").read_bytes()
        check(request,"wythoff/residual.txt",51)
        extended(request,40000,"wythoff/late.txt",989)
        report("35 remaining prefixes and 16 cross-checks plus dependencies, 989 window certificates, all passed")
        report("All finite checks passed")

if __name__=="__main__":
    main()
