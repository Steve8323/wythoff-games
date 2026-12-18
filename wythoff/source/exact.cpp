// Finite, direct checks for infinite-tail certificates. Use c++ -std=c++17 -O2 exact.cpp
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <tuple>
#include <string>
#include <cstdlib>
using namespace std;
using Key=vector<int>;
using Edge=tuple<Key,int,int>;

int sum(const Key& a){int n=0;for(int i:a)n+=i;return n;}
string name(const Key& a){string n="";for(int i:a)n+=(n.size()?".":"")+to_string(i);return n.size()?n:"0";}
set<Edge> edges(const Key& K){
    set<Edge> e{{{},0,0}};
    for(int k:K){
        set<Edge> f;
        for(const auto& [J,u,r]:e)for(int j=0;j<=k;++j){
            auto A=J;
            if(j)A.insert(upper_bound(A.begin(),A.end(),j),j);
            f.emplace(A,u^(k-j),min(2,r+(k!=j)));
        }
        e.swap(f);
    }
    e.erase({K,0,0});return e;
}
int power(int u){int L=1;while(L<=u)L*=2;return L;}
struct Row{
    vector<int> x; // by gap, -1 indicates not yet seen
    vector<int> mate;
    int s=0,c=0,width=0;
    bool certified=false;
    int at(int d)const{
        if(abs(d)>=(int)x.size()||x[abs(d)]<0)return -1;
        return x[abs(d)]+max(0,-d);
    }
};
struct Move{
    Row *p;
    int u;
    bool single;
    vector<int> v;
    Move(Row* P,int U,int r):p(P),u(U),single(r==1){
        for(int i=0;i<power(u);++i)if((i&u)==i)v.push_back(2*i-u);
    }
};
struct Solver{
    map<Key,Row> rows;
    // j=i XOR u. For v=i-j, the necessary and sufficient bit test is (i&u)=(u+v)/2.
    vector<Move> old;
    int L;
    bool hit(int a,int d,bool always=false){
        for(const auto& m:old){
            if(!always && m.single && m.p->at(d)==a)return true;
            for(int v:m.v){
                int b=m.p->at(d+v);
                if(b>=0 && b<=a && ((a-b)&m.u)==(m.u+v)/2)return true;
            }
        }
        return false;
    }
    bool dead(int a,int d){
        if(a<L)return false;
        for(int t=a;t>a-L;--t)if(!hit(t,d,true))return false;
        return true;
    }
    static bool near(int a,int d,int c,int width){
        // -1-width/16 < a-phi*d-c < width/16
        long long t=16LL*(a-c)-8LL*d;
        return t+16+width>0 && (t-width<0 || (t-width)*(t-width)<320LL*d*d)
              && 320LL*d*d<(t+16+width)*(t+16+width);
    }
    void build(const Key& K,int X){
        old.clear();L=1;
        int parent=0;
        for(auto& [J,u,r]:edges(K)){
            auto& q=rows.at(J);
            if(sum(J)==sum(K)-1)parent=min(parent,q.c);
            old.emplace_back(&q,u,r);
            L=max(L,power(u));
        }
        reverse(old.begin(),old.end());
        Row& p=rows[K];p.mate.assign(X+1,-1);
        int f=0,h=0,maxgone=-1;
        vector<int> holes;
        for(int a=0;a<=X;++a){
            if(p.mate[a]>=0)continue;
            int d=-1;
            for(int i=0;i<(int)holes.size();){
                int b=holes[i];
                if((a+b>=(int)p.mate.size()||p.mate[a+b]<0)&&!hit(a,b)){
                    d=b;holes.erase(holes.begin()+i);break;
                }
                if(dead(a,b)){
                    maxgone=max(maxgone,b);h++;holes.erase(holes.begin()+i);
                }else ++i;
            }
            if(d<0){
                while(hit(a,f)){holes.push_back(f++);}
                d=f++;p.x.resize(f,-1);
            }
            assert(p.x[d]<0);
            p.x[d]=a;
            if(a+d>=(int)p.mate.size())p.mate.resize(a+d+1,-1);
            assert(p.mate[a+d]<0);
            p.mate[a]=a+d;p.mate[a+d]=a;
        }
        for(int d:holes)maxgone=max(maxgone,d);
        p.c=1-(p.at(0)>=0)-2*(h+int(holes.size()));
        int start=max(2,maxgone+1),lastx=-1,lasty=-1;
        for(int i=0;i<f;++i)if(p.x[i]>=0){
            int a=p.x[i];
            if(a<=lastx||a+i<=lasty)start=max(start,i+1);
            lastx=max(a,lastx);lasty=max(a+i,lasty);
        }
        int D=f-1;
        bool window=false,margin=true,dep=true;
        int s=start;
        for(int j=0;j<=16;++j){
            p.width=3+8*j;
            s=start;
            for(int i=D;i>=start;--i)if(!near(p.x[i],i,p.c,p.width)){
                s=i+1;break;
            }
            window=s<D && p.at(s)+s<p.at(D) && D>2;
            if(window)break;
        }
        p.s=s;
        for(auto& m:old){
            long long z=16LL*(m.p->c-p.c-1)-p.width-m.p->width-8*m.u;
            if(z<=0 || z*z<=320LL*m.u*m.u)margin=false;
            if(!m.p->certified||D+1-m.u<m.p->s)dep=false;
        }
        vector<int>().swap(p.mate);
        p.certified=window&&holes.empty()&&margin&&dep;
        cout<<name(K)<<" "<<D<<" "<<p.c<<" "<<parent-p.c<<" "<<h<<" "<<maxgone<<" "<<s<<" "<<p.width<<" "
            <<(p.certified?"PASS":!holes.empty()?"live":!window?"short":!margin?"margin":"dep")<<"\n";
    }
};
int main(int argc,char** argv){
    if(argc!=5 && argc!=6)return 1;
    int k=atoi(argv[1]),w=atoi(argv[2]),m=atoi(argv[3]),X=atoi(argv[4]);
    if(k<1||k>256||w<1||w>256||m<1||m>256||X<10||X>500000)return 2;
    Solver v;
    if(argc==6) {
        // Optional output of the desired certified row, as an ordered list of a(d).
        string key=argv[5];
        if(key.empty())return 2;
    }
    set<pair<int,Key>> todo{{0,{}}};
    while(!todo.empty()){
        auto [n,K]=*todo.begin();todo.erase(todo.begin());
        v.build(K,X);
        if(argc==6 && name(K)==argv[5]){
            auto& p=v.rows.at(K);
            if(!p.certified)return 3;
            cout<<"TABLE";
            for(int a:p.x)cout<<" "<<a;
            cout<<"\n";return 0;
        }
        if((int)K.size()<w)
            for(int j=K.empty()?1:K.back();j<=k&&j+n<=m;++j){
                Key J=K;J.push_back(j);
                todo.emplace(n+j,J);
            }
    }
    return argc==6 ? 4 : 0;
}
