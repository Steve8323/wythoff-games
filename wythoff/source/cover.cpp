// Check the strong breakpoint condition using only the certified offsets 0..61.
// Compile with C++17. Feed single.txt on standard input.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>
#include <string>
using namespace std;
long long A(int x){
    if(x<0)return -1-A(-x);
    long long s=5LL*x*x,z=(long long)sqrt((double)s);
    assert(z*z<=s && (z+1)*(z+1)>s);
    return (z+x)/2;
}
int main(){
    vector<int> c;
    for(int i=0;i<=61;i++){
        int k,d,a,b,h,m,s,t;
        string ok;
        cin>>k>>d>>a>>b>>h>>m>>s>>t>>ok;
        assert(cin&&k==i&&ok=="PASS");
        c.push_back(a);
    }
    long long count=0,phases=0;
    for(int k=62;k<=8192;++k){
        int L=1;while(L<=k)L*=2;
        vector<vector<int>> step(2*k+1);
        vector<int> n(L,0);
        int missing=L;
        for(int j=0;j<=61;j++)for(int i=0;i<L;++i){
            int u=k-j,v=i-(i^u);
            int r=(c[j]+i+A(v)+64*L)%L;
            step[k+v].push_back(r);
            if(!n[r]++)missing--;
        }
        vector<int> w;
        for(int v=-k;v<=k;++v)if(step[v+k].size())w.push_back(v);
        // Sort fractional parts of -phi*v exactly.
        sort(w.begin(),w.end(),[](int x,int y){
            return A(y-x)<A(-x)-A(-y);
        });
        for(int v:w){
            ++phases;
            for(int r:step[v+k])if(!--n[r])++missing;
            if(missing){
                cout<<"bounded through "<<k-1<<", first inconclusive k "<<k<<", phase shift "<<v
                    <<", uncovered residue "<<(find(n.begin(),n.end(),0)-n.begin())<<", modulus "<<L<<"\n";
                cout<<"complete earlier rows, residue-phase tests "<<count<<", breakpoint groups visited "<<phases<<"\n";
                return 0;
            }
            for(int r:step[v+k])if(!n[(r+(v!=0))%L]++)missing--;
        }
        count+=L*(long long)w.size();
    }
    cout<<"bounded through 8192\n";
}
