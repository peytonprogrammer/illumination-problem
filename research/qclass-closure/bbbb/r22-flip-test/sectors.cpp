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
bool reflex(int id){
    return id==1||id==3||id==7||id==8||id==9||id==13||id==15||id==18||id==20;
}
// Score open angular sectors with colored boundary spokes.
// If at least pi is available, reducing its interior spokes to one pays a charge.
int capacity(const Mesh& m,int h) {
    if(!reflex(m[h].from))return 0;
    auto next_around=[&](int x){return m[m[m[m[x].next].next].twin].from==m[x].from?
                                       m[m[m[x].next].next].twin:-1;};
    int first=h, mask=0;
    do{
        if(color(m[m[first].next].from))break;
        first=next_around(first);
    }while(first!=h);
    if(!color(m[m[first].next].from))return 0;
    int x=first,sign=1,k=0,c0=color(m[m[first].next].from),value=0;
    Vec start=m[x].v;
    bool large=false;
    do{
        int prev=m[m[x].next].next, y=m[prev].twin;
        if(m[prev].v.x==m[y].v.x && m[prev].v.y==m[y].v.y)sign=-sign;
        Vec end=m[y].v*sign;
        if(start.cross(end)<=0)large=true;
        ++k;
        int c=color(m[m[y].next].from);
        if(c){
            mask|=1<<c;
            if(c!=c0){
                if(large && k==2)value+=100;
                else if(large)value+= k<=3?49:k==4?38:25;
                else value+=7;
            }
            start=end;large=false;k=0;c0=c;
        }
        x=y;
    }while(x!=first);
    return value+(mask==6?17:4);
}
int structural(const Mesh& m){
    int value=0;array<bool,26>seen{};
    for(int i=0;i<144;i++)if(!seen[m[i].from]){
        seen[m[i].from]=true;value+=capacity(m,i);
    }
    return value;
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
    array<int,4> vertices={a,b,c,d}; // v, s, u, t keep their origins in this flip
    auto score=[&]{
        int value=0;
        for(int i=0;i<4;i++){
            bool fresh=true;
            for(int j=0;j<i;j++)fresh &= m[vertices[j]].from!=m[vertices[i]].from;
            if(fresh)value+=capacity(m,vertices[i]);
        }
        return value;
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
        int energy=structural(mesh);
        for(int i=0;i<45000;i++){
            int h=rng()%144;
            Mesh old=mesh;
            auto move=flip(mesh,h);
            if(!move.ok)continue;
            double temp=8.+36.*exp(-i/8000.);
            if(move.delta<0 && uniform(rng)>exp(move.delta/temp)){
                mesh=old;continue;
            }
            steps.push_back(h);energy+=move.delta;
            if(i%1300==0)assert(energy==structural(mesh));
            if(move.delta<=0 || energy<record*100)continue;
            int k=count(mesh);
            if(i%500==0)assert(k==count(mesh));
            if(k>record){
                assert(k==count(mesh));
                record=k;best=mesh;witness=steps;
                ofstream out("sector-flips.txt");
                for(int edge:steps)out<<edge<<'\n';
                cerr<<"sweep "<<run<<" step "<<i<<" candidates "<<k<<" flips "<<steps.size()<<'\n';
                if(k>=target)return 0;
            }
        }
    }
}
