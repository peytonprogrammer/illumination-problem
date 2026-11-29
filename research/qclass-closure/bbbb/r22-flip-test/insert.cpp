// Exact flips on oriented triangles. Each face uses its own coordinate chart.
#include <array>
#include <cassert>
#include <cstdlib>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>

using namespace std;
struct Vec {
    long long x, y;
    Vec operator+(Vec o) const {return {x+o.x,y+o.y};}
    Vec operator-(Vec o) const {return {x-o.x,y-o.y};}
    Vec operator*(long long s) const {return {x*s,y*s};}
    long long cross(Vec o) const {return x*o.y-y*o.x;}
};
struct Half {int from,next,twin; Vec v;};
using Mesh=array<Half,144>;
int color(int i){return i<22?0:1+i%2;}
int opposite(const Mesh& m,int h){return m[m[m[h].next].next].from;}
int candidate(const Mesh& m,int h){
    return color(opposite(m,h))*color(opposite(m,m[h].twin))==2;
}
int count(const Mesh& m) {
    int n=0;
    for(int h=0;h<144;h++) if(h<m[h].twin)n+=candidate(m,h);
    return n;
}
int local(const Mesh& m,const array<int,5>& edges) {
    int n=0;
    for(int h:edges)n+=candidate(m,h);
    return n;
}
struct Flip {int delta; bool ok;};
Flip flip(Mesh& m,int h) {
    int H=m[h].twin, a=m[h].next, b=m[a].next, c=m[H].next, d=m[c].next;
    if(H==a || H==b)return {0,false};
    Vec uv=m[h].v, vu=m[H].v;
    int sign=(uv.x==vu.x && uv.y==vu.y)?-1:1;
    Vec s=uv+m[a].v, t=m[c].v*sign;
    if((t-s).cross(uv-s)<=0 || (s-t).cross(t*(-1))<=0) return {0,false};
    Vec st=t-s;
    if(abs(st.x)>10000000 || abs(st.y)>10000000)return {0,false};
    array<int,5> edges={h,a,b,c,d};
    // In a folded surrounding patch the same outside edge can appear twice.
    for(int i=0;i<5;i++)
        for(int j=0;j<i;j++)
            if(edges[j]==m[edges[i]].twin)edges[i]=edges[j];
    auto score=[&]{
        int n=0;
        for(int i=0;i<5;i++){
            bool seen=false;
            for(int j=0;j<i;j++)seen|=edges[i]==edges[j];
            if(!seen)n+=candidate(m,edges[i]);
        }
        return n;
    };
    int before=score();
    m[h].from=m[b].from; m[H].from=m[d].from;
    m[h].v=st; m[H].v=st*(-1);
    m[c].v=m[c].v*sign; m[d].v=m[d].v*sign;
    m[h].next=d; m[d].next=a; m[a].next=h;
    m[H].next=b; m[b].next=c; m[c].next=H;
    return {score()-before,true};
}
#include <set>
#include <sstream>
int main(int argc,char**argv){
    ifstream input("seed.dat");Mesh base;
    for(int i=0;i<144;i++){auto&q=base[i];input>>q.from>>q.v.x>>q.v.y>>q.twin;q.next=i%3==2?i-2:i+1;}
    ifstream prior(argv[1]);int h; vector<int> earlier;
    while(prior>>h){assert(flip(base,h).ok);earlier.push_back(h);}
    array<int,144> id{};array<int,72> hs{};int num=0;
    for(int i=0;i<144;i++)if(i<base[i].twin){id[i]=id[base[i].twin]=num;hs[num++]=i;}
    ifstream choice("pool-choice.txt");set<int> rows;while(choice>>h)rows.insert(h);
    ifstream data("pool-normals.dat");array<int,72> n{};
    for(int row=0;data.peek()!=EOF;row++){int x;for(int i=0;i<72;i++){if(!(data>>x))break;if(rows.count(row))n[i]+=x;}}
    int total=0;for(int x:n)total+=max(0,x);
    mt19937 rng(330);
    cerr<<"starting intersections "<<total<<"\n";
    for(int run=0;run<300;run++){
        Mesh m=base;auto g=n;int val=total;vector<int> path;
        for(int step=0;step<900;step++){
            if(count(m)>=17){
                ofstream out("certified-flips.txt");for(int e:earlier)out<<e<<"\n";for(int e:path)out<<e<<"\n";
                cerr<<"replayed "<<count(m)<<" with "<<path.size()<<" extra flips\n";return 0;
            }
            vector<int> choices;int best=-10000;
            for(int i=0;i<72;i++){
                int e=hs[i],f=m[e].twin,a=m[e].next,b=m[a].next,c=m[f].next,d=m[c].next;
                if(g[i]<0)continue;
                Mesh copy=m;if(!flip(copy,e).ok)continue;
                int alt=max(g[id[a]]+g[id[c]],g[id[b]]+g[id[d]])-g[i];
                int gain=max(g[i],0)-max(alt,0);
                int rank=gain*20+(alt<0?8:0)+min(g[i],4);
                if(rank<best)continue;
                if(rank>best){choices.clear();best=rank;}
                choices.push_back(i);
            }
            if(choices.empty())break;
            int i=choices[rng()%choices.size()],e=hs[i],f=m[e].twin,a=m[e].next,b=m[a].next,c=m[f].next,d=m[c].next;
            int alt=max(g[id[a]]+g[id[c]],g[id[b]]+g[id[d]])-g[i];
            val+=max(alt,0)-max(g[i],0);g[i]=alt;
            assert(flip(m,e).ok);path.push_back(e);
            if(step==30 && run==0)cerr<<"remaining "<<val<<" candidates "<<count(m)<<"\n";
            if(val==0 && count(m)<17){cerr<<"no crossings; only "<<count(m)<<" candidates\n";return 1;}
        }
    }
}
