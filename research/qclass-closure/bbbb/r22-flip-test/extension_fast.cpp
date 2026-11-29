// Enumerate the same finite-field relaxations as extension_orbits.py.
// The input is that checker's canonical four-byte record for each half-edge.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
struct V { int x,y; };
int P,N;int inverse_[32];int next_[144],prev_[144];
int mod(int x){int r=x%P;return r<0?r+P:r;}
int det(V a,V b){return mod(a.x*b.y-a.y*b.x);}
V sub(V a,V b){return {mod(a.x-b.x),mod(a.y-b.y)};}
V add(V a,V b){return {mod(a.x+b.x),mod(a.y+b.y)};}
V neg(V a){return {mod(-a.x),mod(-a.y)};}
bool equal(V a,V b){return a.x==b.x&&a.y==b.y;}
int color(int v){return v>=22?1+v%2:((v==2||v==14||v==19)?3:0);}
using I=array<int,144>;using W=array<V,144>;
string canon(const I& st,const W& vs,const I& nx,const I& tw) {
    I order{},number;number.fill(-1);int len=0;
    auto visit=[&](int h){for(int j=0;j<3;j++){number[h]=len;order[len++]=h;h=nx[h];}};
    visit(0);for(int i=0;i<len;i++){int t=tw[order[i]];if(t<144&&number[t]<0)visit(t);}
    assert(len==N);
    V u=vs[0],v=vs[nx[0]];int ia=inverse_[det(u,v)];assert(ia);
    string s(4*N,0);bool minus=false;
    for(int i=0;i<N;i++){int h=order[i];V w={mod(det(vs[h],v)*ia),det(u,vs[h])};
        if(i%3==0){V n=neg(w);minus=w.x>n.x||(w.x==n.x&&w.y>n.y);}
        if(minus)w=neg(w);
        s[4*i]=st[h];s[4*i+1]=w.x;s[4*i+2]=w.y;s[4*i+3]=tw[h]>=144?tw[h]:number[tw[h]];
    }
    return s;
}
int main(int argc,char**argv){
    P=atoi(argv[1]);int cap=atoi(argv[2]);string key;int z;
    while(cin>>z)key.push_back(z);
    N=key.size()/4;assert(N>0&&N<=144);
    for(int i=1;i<P;i++)for(int j=1;j<P;j++)if((i*j)%P==1)inverse_[i]=j;
    for(int i=0;i<N;i++){next_[i]=i-i%3+(i+1)%3;prev_[i]=i-i%3+(i+2)%3;}
    unordered_set<string> seen;vector<const string*> queue;
    queue.push_back(&*seen.insert(key).first);int best=0;
    for(size_t at=0;at<queue.size();at++){
        const string&s=*queue[at];I st,tw,nx;W vs;int score=0;
        for(int i=0;i<N;i++){
            st[i]=(uint8_t)s[4*i];vs[i]={(uint8_t)s[4*i+1],(uint8_t)s[4*i+2]};tw[i]=(uint8_t)s[4*i+3];nx[i]=next_[i];
        }
        for(int h=0;h<N;h++){
            int t=tw[h];if(t>=144||h>=t)continue;
            int a=next_[h],b=prev_[h],c=next_[t],d=prev_[t];
            int cs=color(st[b]),ct=color(st[d]);if(cs*ct==2)score++;
            if(t==a||t==b||(cs&&ct&&cs!=ct))continue;
            V u=vs[h];bool invert=equal(u,vs[t]);
            assert(equal(u,invert?vs[t]:neg(vs[t])));
            V S=add(u,vs[a]),T=invert?neg(vs[c]):vs[c],Vnew=sub(T,S),D=invert?neg(vs[d]):vs[d];
            int old=det(u,vs[a])+det(vs[t],vs[c]),n1=det(Vnew,D),n2=det(neg(Vnew),vs[b]);
            assert(old<P&&old>=2);if(!n1||!n2||n1+n2!=old)continue;
            int sh=st[h],sH=st[t];V vh=vs[h],vH=vs[t],vc=vs[c],vd=vs[d];
            st[h]=st[b];st[t]=st[d];vs[h]=Vnew;vs[t]=neg(Vnew);vs[c]=T;vs[d]=D;
            nx[h]=d;nx[d]=a;nx[a]=h;nx[t]=b;nx[b]=c;nx[c]=t;
            string key2=canon(st,vs,nx,tw);
            auto item=seen.insert(move(key2));
            if(item.second){
                if((int)seen.size()>cap){cout<<"cap "<<cap<<" "<<max(best,score)<<"\n";return 0;}
                queue.push_back(&*item.first);
            }
            st[h]=sh;st[t]=sH;vs[h]=vh;vs[t]=vH;vs[c]=vc;vs[d]=vd;
            for(int i:{h,a,b,t,c,d})nx[i]=next_[i];
        }
        best=max(best,score);
    }
    cout<<"full "<<seen.size()<<" "<<best<<"\n";
}
