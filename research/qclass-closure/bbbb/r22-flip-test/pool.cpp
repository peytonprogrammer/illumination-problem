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
#include <map>
#include <sstream>
using Coords=array<int,72>;
struct Patch{array<int,5> keys;vector<array<int,5>> log;Coords normal;array<Coords,5> arcs;};
int main(int argc,char**argv){
    ifstream input("seed.dat");Mesh origin;
    for(int i=0;i<144;i++){
        auto&q=origin[i];input>>q.from>>q.v.x>>q.v.y>>q.twin;q.next=i%3==2?i-2:i+1;
    }
    ifstream prior(argv[2]);int h;
    while(prior>>h){assert(flip(origin,h).ok);}
    array<int,144> id;int num=0;for(int i=0;i<144;i++)if(i<origin[i].twin){id[i]=id[origin[i].twin]=num++;}
    vector<Patch> patches;map<Coords,int> known;
    auto store=[&](const Mesh&m,const array<Coords,72>& coords,int h,const vector<array<int,5>>& history){
        if(!candidate(m,h))return;
        int H=m[h].twin;array<int,5> k={id[h],id[m[h].next],id[m[m[h].next].next],id[m[H].next],id[m[m[H].next].next]};
        Coords norm={};set<int> arc(k.begin(),k.end());for(int i:arc)for(int j=0;j<72;j++)norm[j]+=coords[i][j];
        if(known.count(norm))return;
        known[norm]=patches.size();array<Coords,5> arcs;for(int l=0;l<5;l++)arcs[l]=coords[k[l]];patches.push_back({k,history,norm,arcs});
    };
    mt19937 rng(atoi(argv[1]));array<Coords,72> base={};for(int i=0;i<72;i++)base[i][i]=-1;
    for(int i=0;i<144;i++)if(i<origin[i].twin)store(origin,base,i,{});
    int nbase=patches.size();
    for(int run=0;run<atoi(argv[3]) && patches.size()<1600;run++){
        Mesh m=origin;array<Coords,72> coords=base; vector<array<int,5>> hist;
        for(int j=0;j<1600;j++){
            int e=rng()%144,H=m[e].twin,a=m[e].next,b=m[a].next,c=m[H].next,d=m[c].next;
            Mesh old=m;auto mv=flip(m,e);if(!mv.ok)continue;
            if(mv.delta<0 && rng()%5!=0){m=old;continue;}
            array<int,5> k={id[e],id[a],id[b],id[c],id[d]};hist.push_back(k);
            for(int i=0;i<72;i++)coords[k[0]][i]=max(coords[k[1]][i]+coords[k[3]][i],coords[k[2]][i]+coords[k[4]][i])-coords[k[0]][i];
            for(int x:{e,a,b,c,d})store(m,coords,x,hist);
        }
    }
    cerr<<"collected "<<patches.size()<<" candidates from base "<<nbase<<"\n";
    ofstream out("pool.dat");out<<patches.size()<<" "<<nbase<<"\n";
    for(int i=0;i<(int)patches.size();i++){
        auto&dst=patches[i];
        for(int j=0;j<i;j++){
            auto intersects=[&](const Patch& src,const Patch& target){
                for(Coords n:src.arcs){
                    for(auto k:target.log)n[k[0]]=max(n[k[1]]+n[k[3]],n[k[2]]+n[k[4]])-n[k[0]];
                    for(int key:target.keys)if(n[key]>0)return true;
                }
                return false;
            };
            bool conflict=intersects(patches[j],dst)||intersects(dst,patches[j]);
            if(conflict)out<<j<<" ";
        }
        out<<"\n";
    }
    ofstream all_arcs("pool-arcs.dat");for(auto&p:patches){for(auto&arc:p.arcs){for(int v:arc)all_arcs<<v<<" ";}all_arcs<<"\n";}
    ofstream normals("pool-normals.dat");
    for(auto&p:patches){for(int v:p.normal)normals<<v<<" ";normals<<"\n";}
    ofstream table("pool-patches.dat");
    for(auto&p:patches){
        for(auto x:p.keys)table<<x<<" ";table<<p.log.size()<<" ";
        for(auto k:p.log)table<<k[0]<<" ";table<<"\n";
    }
}
