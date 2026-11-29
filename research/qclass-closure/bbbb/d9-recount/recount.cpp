// Enumerate strict polyomino boundaries by horizontal rows. No cell-growth code.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>

int pop(int mask) { return __builtin_popcount(static_cast<unsigned>(mask)); }
int starts(int mask) { return mask & ~(mask << 1); }
int runs(int mask) { return pop(starts(mask)); }
using Frontier = std::array<int,9>;
struct Step { int row, size, cost, even, odd, state; };
struct State { Frontier labels; int mask; bool connected; std::vector<Step> steps; };
int width, limit, full, mirror[512], rows[19];
std::vector<State> states;
std::map<Frontier,int> numbers;
long long counts[19][23][3]{};

// Labels encode the connected components below the current cut.
int intern(const Frontier &labels) {
    auto found=numbers.find(labels);
    if(found!=numbers.end()) return found->second;
    int mask=0, groups=0;
    for(int x=0;x<width;x++) if(labels[x]) {
        mask |= 1<<x;
        groups |= 1<<labels[x];
    }
    int id=states.size();
    numbers[labels]=id;
    states.push_back({labels,mask,pop(groups)==1,{}});
    return id;
}

struct Forest {
    int parent[20];
    Forest() { for(int i=0;i<20;i++) parent[i]=i; }
    int root(int i) { while(parent[i]!=i) i=parent[i]; return i; }
    bool link(int a,int b) {
        a=root(a); b=root(b);
        if(a==b) return false;
        parent[b]=a;
        return true;
    }
};

void build() {
    intern({});
    for(size_t i=0;i<states.size();i++) {
        const auto old=states[i].labels;
        int prev=states[i].mask;
        std::vector<Step> next;
        for(int row=1;row<=full;row++) {
            int common=prev&row;
            if(prev && !common) continue;
            int gone=prev&~row, added=row&~prev;
            if(((gone<<1)|(gone>>1)) & added) continue; // diagonal pinch
            Forest components;
            int needed=0,touched=0,run=0;
            Frontier out{};
            bool cycle=false;
            for(int x=0;x<width;x++) {
                if(old[x]) needed |= 1<<old[x];
                if(!(row & (1<<x))) continue;
                if(!x || !(row & (1<<(x-1)))) run=10+x;
                out[x]=run;
                if(common & (1<<x)) {
                    touched |= 1<<old[x];
                    if((starts(common) & (1<<x)) && !components.link(old[x],run)) cycle=true;
                }
            }
            if(cycle || touched!=needed) continue;
            int names[20]={}, used=0;
            for(int &label:out) if(label) {
                int root=components.root(label);
                if(!names[root]) names[root]=++used;
                label=names[root];
            }
            int marks=common & (common<<1);
            next.push_back({row,pop(row),2*runs(prev^row),pop(marks&0x155),pop(marks&0xaaa),intern(out)});
        }
        std::sort(next.begin(),next.end(),[](auto a,auto b){ return a.size<b.size; });
        states[i].steps=std::move(next);
    }
}

bool same(const int *other,int h,bool rev_y,bool rev_x) {
    for(int y=0;y<h;y++) {
        int r=other[rev_y ? h-1-y:y];
        if(rows[y]!=(rev_x ? mirror[r]:r)) return false;
    }
    return true;
}
int stabilizer(int h) {
    int weight=1;
    weight+=same(rows,h,false,true)+same(rows,h,true,false)+same(rows,h,true,true);
    if(width!=h) return 2*weight; // common denominator eight for both box shapes
    int transposed[19]={};
    for(int y=0;y<h;y++) for(int bits=rows[y];bits;bits&=bits-1)
        transposed[__builtin_ctz(static_cast<unsigned>(bits))] |= 1<<y;
    for(int a=0;a<2;a++) for(int b=0;b<2;b++) weight+=same(transposed,h,a,b);
    return weight;
}
void walk(int id,int h,int area,int turns,int covered,std::array<int,4> marks,int pairs) {
    const State &st=states[id];
    if(h>=width && st.connected && covered==full) {
        int walls=turns+2*runs(st.mask);
        if(walls<=22) {
            int weight=stabilizer(h);
            counts[area][walls][0]+=weight;
            if(pairs) counts[area][walls][1]+=weight;
            counts[area][walls][2]+=pairs*weight;
        }
    }
    for(const Step &s:st.steps) {
        int n=area+s.size;
        if(n>limit) break;
        int new_turns=turns+s.cost, cols=covered|s.row;
        if(new_turns+2>22 || n+std::max(width-h-1,pop(full^cols))>limit) continue;
        rows[h]=s.row;
        auto m=marks;
        int a=2*(h%2),b=a+1;
        int p=pairs+s.even*m[a]+s.odd*m[b]+s.even*(s.even-1)/2+s.odd*(s.odd-1)/2;
        m[a]+=s.even; m[b]+=s.odd;
        walk(s.state,h+1,n,new_turns,cols,m,p);
    }
}
int main(int argc,char **argv) {
    if(argc!=2 || (limit=std::atoi(argv[1]))<1 || limit>18) return 2;
    for(width=1;2*width-1<=limit;width++) {
        full=(1<<width)-1;
        for(int i=1;i<=full;i++) mirror[i]=(mirror[i>>1]>>1)|((i&1)<<(width-1));
        states.clear(); numbers.clear(); build();
        walk(0,0,0,0,0,{},0);
    }
    std::cout<<"area\twalls\trooms\teligible\tpairs\n";
    for(int n=1;n<=limit;n++) for(int w=4;w<=22;w+=2) if(counts[n][w][0]) {
        std::cout<<n<<'\t'<<w;
        for(long long c:counts[n][w]) {
            if(c%8) return 3;
            std::cout<<'\t'<<c/8;
        }
        std::cout<<'\n';
    }
}
