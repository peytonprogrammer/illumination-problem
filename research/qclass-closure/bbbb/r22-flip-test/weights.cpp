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
int priorities[26];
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
    return (value+(mask==6?17:4))*priorities[m[h].from]/100;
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
struct Node {
    Mesh mesh;
    int k,energy,prev;
    vector<int> path;
};
int main(int argc,char**argv){
    mt19937 rng(atoi(argv[1]));
    int rounds=atoi(argv[2]);
    Mesh init;
    ifstream input("seed.dat");
    for(int i=0;i<144;i++){
        auto &q=init[i];input>>q.from>>q.v.x>>q.v.y>>q.twin;
        q.next=i%3==2?i-2:i+1;
    }
    for(int& x:priorities)x=100;
    vector<Node> nodes;
    vector<int> initpath;
    ifstream prior(argv[3]); int h;
    while(prior>>h){assert(flip(init,h).ok);initpath.push_back(h);}
    int record=count(init); nodes.push_back({init,record,structural(init),-1,initpath});
    vector<int> pool={0};
    uniform_real_distribution<> uniform(0,1);
    int toprating=0;
    for(int i=0;i<rounds;i++){
        int parent=pool[rng()%pool.size()];
        if(rng()%4){
            for(int t=0;t<4;t++){
                int next=pool[rng()%pool.size()];
                if(nodes[next].k*60+nodes[next].energy>nodes[parent].k*60+nodes[parent].energy)parent=next;
            }
        }
        Mesh mesh=nodes[parent].mesh;
        for(int& x:priorities)x=60+(rng()%101);
        int energy=structural(mesh);
        vector<int> path,kept;
        int n=1000+rng()%10000;
        double peak=13.+rng()%60;
        Node elite=nodes[parent];elite.prev=parent;elite.path.clear();
        int elite_rating=-1000000, offset=rng()%40;
        for(int j=0;j<n;j++){
            int edge=rng()%144;Mesh old=mesh;auto move=flip(mesh,edge);
            if(!move.ok)continue;
            double temp=4.0+peak*(n-j)/n;
            if(move.delta<0 && uniform(rng)>exp(move.delta/temp)){mesh=old;continue;}
            energy+=move.delta;path.push_back(edge);
            if(j<n/5 || (j%83!=offset && move.delta<40))continue;
            int k=count(mesh);
            int rating=k*55+energy+int(rng()%33);
            if(k>record){
                record=k;cerr<<"round "<<i<<" candidates "<<k<<" potential "<<energy<<'\n';
                ofstream out(argv[4]);
                vector<int> anc;
                for(int z=parent;z!=-1;z=nodes[z].prev)anc.push_back(z);
                for(auto it=anc.rbegin();it!=anc.rend();it++)
                    for(int e:nodes[*it].path)out<<e<<'\n';
                for(int e:path)out<<e<<'\n';
                if(k>=17)return 0;
            }
            if(rating>elite_rating){
                elite_rating=rating;elite.mesh=mesh;elite.k=k;elite.energy=energy;
                kept.assign(path.begin(),path.end());
            }
        }
        if(kept.empty())continue;
        assert(elite.energy==structural(elite.mesh));
        for(int& x:priorities)x=100;
        elite.energy=structural(elite.mesh);
        elite.path=move(kept);int id=nodes.size();nodes.push_back(move(elite));
        if(pool.size()<32)pool.push_back(id);
        else{
            int slot=rng()%pool.size();
            if(rng()%3 && nodes[id].k<nodes[pool[slot]].k-1)continue;
            pool[slot]=id;
        }
    }
}
