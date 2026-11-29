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
int potential(const Mesh& m,int h){
    int t=m[h].twin;
    int a=color(opposite(m,h)),b=color(opposite(m,t));
    if(color(m[h].from)||color(m[t].from))return 0;
    return (a*b==2?10:0)+(a!=0)+(b!=0);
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
            if(!seen)n+=potential(m,edges[i]);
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
int main(int argc,char**argv){
    int sweeps=argc>1?atoi(argv[1]):100, target=17;
    mt19937 rng(argc>2?atoi(argv[2]):20261129);
    Mesh initial;
    ifstream input("seed.dat");
    for(int i=0;i<144;i++){
        auto &q=initial[i];input>>q.from>>q.v.x>>q.v.y>>q.twin;
        q.next=i%3==2?i-2:i+1;
    }
    assert(input);
    Mesh best=initial;int record=count(best);
    vector<int> witness;
    if(argc>3){
        ifstream prior(argv[3]); int h;
        while(prior>>h){assert(flip(best,h).ok);witness.push_back(h);}
        record=count(best);
    }
    uniform_real_distribution<> uniform(0,1);
    for(int run=0;run<sweeps;run++){
        bool use_best=run%25!=0;
        Mesh mesh=use_best?best:initial;
        vector<int> steps=use_best?witness:vector<int>{};
        int energy=0; for(int j=0;j<144;j++)if(j<mesh[j].twin)energy+=potential(mesh,j);
        for(int i=0;i<45000;i++){
            int h=rng()%144;
            Mesh old=mesh;
            auto move=flip(mesh,h);
            if(!move.ok)continue;
            double temp=10*(0.10+0.52*exp(-i/9000.));
            if(move.delta<0 && uniform(rng)>exp(move.delta/temp)){
                mesh=old;continue;
            }
            steps.push_back(h);energy+=move.delta;
            if(energy < 10*(record+1))continue;
            int k=count(mesh);
            
            if(k>record){
                assert(k==count(mesh));
                record=k;best=mesh;witness=steps;
                ofstream out("optimized-flips.txt");
                for(int edge:steps)out<<edge<<'\n';
                cerr<<"sweep "<<run<<" step "<<i<<" candidates "<<k<<" flips "<<steps.size()<<'\n';
                if(k>=target)return 0;
            }
        }
    }
}
