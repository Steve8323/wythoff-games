// Independent enumeration. No original solver, tables, cutoffs, rate or deadline theorems.
// c++ -O2 -std=c++17 independent.cpp -o check && ./check 21 60000
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
using Key=vector<int>;
using Counts=array<int,22>;
const int N=65536, W=128, L=32, INF=100000000;
int ideal[N], X, maxsum;
long long worked=0,fast=0,stored=0;
struct Row{
    struct Diff {uint16_t gap,val;};
    vector<Diff> changes;
    vector<int> start,minimum;
    int last=-1, c=0, s=0;
    int at(int g)const{
        if(g>last)return -1;
        int l=start[g/W],r=start[g/W+1];
        auto it=lower_bound(changes.begin()+l,changes.begin()+r,g,[](Diff a,int b){return a.gap<b;});
        if(it!=changes.begin()+r&&it->gap==g)return it->val==65535?-1:it->val;
        return ideal[g]+c;
    }
    void save(const vector<int>& data){
        for(int g=0;g<=last;g++){
            if(g%W==0){start.push_back(changes.size());minimum.push_back(INF);}
            int a=data[g];
            if(a>=0)minimum.back()=min(minimum.back(),a-ideal[g]);
            if(a<0||a!=ideal[g]+c){
                assert(++stored<24000000);
                changes.push_back({uint16_t(g),uint16_t(a<0?65535:a)});
            }
        }
        start.push_back(changes.size());
        changes.shrink_to_fit();
        for(int g=0;g<=last;g++)assert(at(g)==data[g]);
    }
};
map<Key,Row> solved;
string name(const Key& k){string out;for(int x:k)out+=(out.empty()?"":".")+to_string(x);return out.empty()?"0":out;}
// Canonicalize assignments only among equal starting heaps.
// For such heaps it suffices to try removals in nondecreasing order.
using Target=tuple<Key,int,bool>;
void assignments(const Key& k,int pos,Counts& cnt,int last,int u,int n,set<Target>& ans){
    if(pos==(int)k.size()){
        if(n){
            Key j;
            for(int a=1;a<=21;a++)j.insert(j.end(),cnt[a],a);
            ans.emplace(j,u,n==1);
        }
        return;
    }
    int v=k[pos];
    for(int r=pos&&k[pos-1]==v?last:0;r<=v;r++){
        cnt[v-r]++;
        assignments(k,pos+1,cnt,r,u^r,n+(r!=0),ans);
        cnt[v-r]--;
    }
}
struct TargetRow {const Row* row; int u; bool single;};
vector<int> shifts[L];

void build(const Key& k){
    Counts cnt{};set<Target> all;
    assignments(k,0,cnt,0,0,0,all);
    vector<TargetRow> targets;
    vector<int> guard(N/W,INF);
    for(const auto& [j,u,one]:all){
        const Row& t=solved.at(j);
        targets.push_back({&t,u,one});
        // Any hit has signed target gap in [d-u,d+u].  The minimum
        // over three whole blocks only weakens the rejection filter.
        int loss=ideal[u]+int(u!=0);
        for(int m=0;m<(int)t.minimum.size();m++)if(t.minimum[m]!=INF)
            for(int b=max(0,m-1);b<=m+1 && b<N/W;b++)
                guard[b]=min(guard[b],t.minimum[m]-loss);
    }
    sort(targets.begin(),targets.end(),[](auto& a,auto& b){return a.row->c<b.row->c;});
    // A same-prefix move is handled by used coordinates and distinct gaps.
    // For a cross-prefix move test the two variable removals by direct xor.
    auto hit=[&](int x,int d,bool periodic){
        if(x-ideal[d]<guard[d/W]){fast++;return false;}
        for(auto [r,u,one]:targets){
            if(!periodic&&one&&r->at(d)==x)return true;
            for(int shift:shifts[u]){
                int g=d+shift;
                int a=r->at(abs(g));
                if(a<0)continue;
                int i=x-a-max(0,-g),j=x+d-a-max(0,g);
                if(i>=0&&j>=0&&(i^j)==u)return true;
            }
        }
        return false;
    };
    vector<int> a(N,-1);
    vector<bool> used(X+N);
    set<int> freegaps;
    int top=-1,lastx=-1,earlyF=-1,earlyDiag=-1,earlyAssigned=0,earlyCovered=0;
    int delta=0,assigned=0,retired=0,localCovered=0;
    // Once all residues in a full 32-cycle have an XOR witness,
    // adding 32 to both variable removals preserves the test.
    int period=1;
    for(auto& item:targets)while(period<=item.u)period*=2;
    assert(L%period==0);
    auto covered=[&](int x,int d,int len=L){
        if(x<len-1)return false;
        for(int y=x;y>x-len;--y)if(!hit(y,d,true))return false;
        return true;
    };
    vector<pair<int,int>> first;
    for(int x=0;x<=X;x++){
        if(!used[x]){
            worked++;
            int picked=-1;
            for(auto it=freegaps.begin();it!=freegaps.end();){
                int d=*it;
                if(!used[x+d]&&!hit(x,d,false)){picked=d;freegaps.erase(it);break;}
                if(covered(x,d)){it=freegaps.erase(it);retired++;}else ++it;
            }
            while(picked<0){
                int d=++top;
                assert(d<N && !used[x+d]);
                if(hit(x,d,false))freegaps.insert(d);else picked=d;
            }
            assert(a[picked]==-1&&!used[x+picked]);
            a[picked]=x;used[x]=used[x+picked]=true;
            assigned++;lastx=x;delta+=picked==0;
            if(x<=12)first.emplace_back(x,x+picked);
        }
        if(x==2000){
            earlyF=top;earlyDiag=delta;earlyAssigned=assigned;earlyCovered=retired;
            localCovered=retired;
            for(int d:freegaps){
                earlyCovered+=covered(2000,d);
                localCovered+=covered(2000,d,period);
            }
        }
    }
    // This suffix is chosen without reading the earlier certificate windows.
    int holes=top+1-assigned, c=1-delta-2*holes;
    int total=0; for(int item:k)total+=item;
    // Only terminal rows can request a wider window. Test each edge.
    int hundredths=19;
    if(total==maxsum){
        hundredths=118;
        for(auto [r,u,one]:targets)
            if(1000000000LL*(r->c-c)<=2370000000LL+1618033989LL*u)hundredths=19;
    }
    const long long width=10000000LL*hundredths;
    int s=2,highY=-1,highX=-1;
    for(int d=0;d<=top;d++){
        if(a[d]<0){
            assert(covered(lastx,d));s=d+1;continue;
        }
        if(a[d]<=highX||a[d]+d<=highY)s=d+1;
        highX=max(highX,a[d]);highY=max(highY,a[d]+d);
        // phi in (1618033988,1618033989) / 10^9, using the selected tolerance
        long long mid=1000000000LL*(a[d]-c);
        if(mid<=1618033989LL*d-1000000000LL-width||mid>=1618033988LL*d+width)s=d+1;
    }
    s=max(2,s);
    bool ok=top>2 && s<top && a[top]==lastx && a[s]+s<lastx;
    for(auto [r,u,one]:targets){
        ok &= top+1-u>=r->s && 1000000000LL*(r->c-c)>1190000000LL+width+1618033989LL*u;
    }
    if(!ok){
        cerr<<"No direct certificate for "<<name(k)<<" F="<<top<<" s="<<s<<" x="<<lastx<<" c="<<c<<"\n";
        exit(3);
    }
    auto &self=solved[k];self.last=top;self.c=c;self.s=s;
    if(total<maxsum)self.save(a);
    cout<<name(k)<<" "<<c<<" "<<holes<<" "<<delta<<" "<<s<<" "<<top<<" "<<lastx<<" "<<earlyF<<" "<<earlyDiag<<" "<<earlyAssigned<<" "<<earlyCovered<<" "<<hundredths<<" "<<localCovered<<" "<<period;
    for(auto [x,y]:first)cout<<" "<<x<<","<<y;
    cout<<"\n";
}
void partitions(Key& k,int remaining,int maxpart){
    if(!remaining){build(k);return;}
    for(int x=min(maxpart,remaining);x;x--){
        k.insert(k.begin(),x);
        partitions(k,remaining-x,x);
        k.erase(k.begin());
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    int total=maxsum=atoi(argv[1]);X=atoi(argv[2]);
    assert(0<=total&&total<=21&&2000<=X&&X<=65000);
    // floor phi*d via integer comparison, extending a monotone lower bound
    for(int d=1;d<N;d++){
        int b=ideal[d-1]+1;
        while(1LL*(2*b+2-d)*(2*b+2-d)<5LL*d*d)++b;
        ideal[d]=b;
    }
    for(int u=0;u<L;u++){
        set<int> v;for(int i=0;i<L;i++)v.insert(i-(i^u));
        shifts[u].assign(v.begin(),v.end());
    }
    for(int n=0;n<=total;n++){
        Key k;partitions(k,n,n);
        cerr<<"Total "<<n<<" rows "<<solved.size()<<" pairs "<<worked<<" exceptions "<<stored<<" skips "<<fast<<endl;
    }
}

