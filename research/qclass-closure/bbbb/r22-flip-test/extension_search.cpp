// Target the green-corner restriction. A saved flip list is independently replayable.
#define main earlier_search
#include "weights.cpp"
#undef main
#include <string>
using Counts = array<int,3>;
int green(int v){return v==2?0:v==14?1:v==19?2:-1;}
int contact(const Mesh& m,int e){
    int a=opposite(m,e),b=opposite(m,m[e].twin);
    return color(a)?green(b):(color(b)?green(a):-1);
}
Counts contacts(const Mesh& m){
    Counts c{};for(int e=0;e<144;e++)if(e<m[e].twin){
        int g=contact(m,e);if(g>=0)c[g]++;
    }
    return c;
}
int exposed(Counts c){return (c[0]>0)+(c[1]>0)+(c[2]>0);}
int main(int argc,char**argv){
    Mesh base;ifstream input(argv[1]);
    for(int e=0;e<144;e++){
        auto &a=base[e];input>>a.from>>a.v.x>>a.v.y>>a.twin;a.next=e%3==2?e-2:e+1;
    }
    assert(input);
    vector<int> original;ifstream prior(argv[2]);int e;
    while(prior>>e){assert(flip(base,e).ok);original.push_back(e);}
    mt19937 rng(468183);
    vector<Node> nodes;nodes.push_back({base,count(base),0,-1,{}});
    array<vector<int>,4> pools;for(auto& p:pools)p.push_back(0);
    array<int,4> best={-1,-1,-1,14};
    uniform_real_distribution<> rand01(0,1);
    auto save=[&](int p,int j,const vector<int>&path){
        ofstream out(string(argv[3])+"-"+to_string(p)+".txt");vector<int> parents;
        for(int x=j;x!=-1;x=nodes[x].prev)parents.push_back(x);
        for(int i:original)out<<i<<'\n';
        for(auto it=parents.rbegin();it!=parents.rend();++it)
            for(int i:nodes[*it].path)out<<i<<'\n';
        for(int i:path)out<<i<<'\n';
    };
    for(int r=0;r<atoi(argv[4]);r++){
        int g0=rng()%4,mode=rng()%4;
        auto& pool=pools[mode];
        int j=pool[rng()%pool.size()];
        if(rng()%5){
            for(int x=0;x<4;x++){
                int alt=pool[rng()%pool.size()];
                if(nodes[alt].energy>nodes[j].energy)j=alt;
            }
        }
        Mesh m=nodes[j].mesh;Counts c=contacts(m);vector<int> path,kept;
        for(int& w:priorities)w=75+rng()%60;
        int structural_score=structural(m);
        array<int,3> penalties{};for(int g=0;g<3;g++)penalties[g]=g==g0?10:45+rng()%55;
        int unshielded=60+rng()%100;
        auto penalty=[&](Counts a){
            int p=unshielded*max(0,exposed(a)-int(mode!=0));
            for(int g=0;g<3;g++)p+=penalties[g]*a[g];return p;
        };
        Node elite=nodes[j];elite.prev=j;elite.path.clear();int rating=-99999;
        int n=1000+rng()%5000;double peak=20+rng()%75;
        for(int i=0;i<n;i++){
            int h=rng()%144,H=m[h].twin,a=m[h].next,b=m[a].next,d=m[H].next,f=m[d].next;
            array<int,5> adj={h,a,b,d,f};
            Counts nc=c;
            Mesh old=m;auto mv=flip(m,h);if(!mv.ok)continue;
            for(int l=0;l<5;l++){
                int x=adj[l];bool dupe=false;
                for(int v=0;v<l;v++)dupe |= x==adj[v]||old[x].twin==adj[v];
                if(dupe)continue;
                int g=contact(old,x);if(g>=0)nc[g]--;
                g=contact(m,x);if(g>=0)nc[g]++;
            }
            int delta=mv.delta+penalty(c)-penalty(nc);
            if(delta<0 && rand01(rng)>exp(delta/(5.+peak*(n-i)/n))){m=old;continue;}
            structural_score+=mv.delta;c=nc;path.push_back(h);
            if(i%57 && delta<=10)continue;
            int k=count(m),p=exposed(c);
            if(k>best[p]){
                best[p]=k;assert(c==contacts(m));
                if(k>=10) {
                    cerr<<r<<" exposed="<<p<<" K="<<k<<" contacts="<<c[0]<<","<<c[1]<<","<<c[2]<<'\n';
                    save(p,j,path);
                }
                if(k>=17)return 0;
            }
            int merit=k*40+structural_score-penalty(c);
            if(i>n/7 && merit>rating){
                rating=merit;elite.mesh=m;elite.k=k;kept=path;
                int penalty2=exposed(c)>min(mode,1)?200*(exposed(c)-min(mode,1)):0;
                elite.energy=k*140-penalty2-30*(c[0]+c[1]+c[2]);
            }
        }
        if(kept.empty())continue;
        elite.path=move(kept);int id=nodes.size();nodes.push_back(move(elite));
        if(pool.size()<22)pool.push_back(id);
        else pool[rng()%pool.size()]=id;
        if(r%9==0){auto& other=pools[rng()%4];other[rng()%other.size()]=id;}
    }
}
