// Repeat the original certificate test on the full downward closure
// of a supplied list. The input is a list of space-delimited sorted
// positive heap sizes, one fixed prefix per line.
#define main prior_main
#include "../prior/background/exact.cpp"
#undef main
#include <sstream>

int main(int argc,char **argv){
    if(argc!=2)return 2;
    int X=atoi(argv[1]);
    if(X<10||X>500000)return 2;
    set<pair<int,Key>> todo;
    string line;
    while(getline(cin,line)){
        Key k;
        istringstream row(line);
        int a;
        while(row>>a){
            if(a<=0||a>256||(!k.empty()&&a<k.back()))return 2;
            k.push_back(a);
        }
        if(!row.eof()||k.empty())return 2;
        todo.emplace(sum(k),k);
        for(const auto& [j,u,r]:edges(k))todo.emplace(sum(j),j);
    }
    if(todo.empty())return 2;
    Solver solver;
    for(const auto& z:todo)solver.build(z.second,X);
    for(auto& rec:solver.rows)if(!rec.second.certified)return 1;
    return 0;
}
