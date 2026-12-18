// Closed walks on the rooted tree of self-avoiding walks in the brick wall.
#include <array>
#include <iostream>
using U = unsigned __int128;
using Series = std::array<U,29>;
bool used[64][64];
Series count(int x, int y, int n) {
    Series children{}, result{};
    result[0]=1;
    if (!n) return result;
    used[x][y]=true;
    for (auto [a,b] : {std::pair{x-1,y}, {x+1,y}, {x,y+((x+y)%2 ? -1 : 1)}}) {
        if (used[a][b]) continue;
        const auto child=count(a,b,n-1);
        for (int i=0;i<n;i++) children[i]+=child[i];
    }
    used[x][y]=false;
    for (int i=1;i<=n;i++)
        for(int j=0;j<i;j++)
            result[i]+=children[j]*result[i-1-j];
    return result;
}
void print(U v) {
    if (v>=10) print(v/10);
    std::cout<<int(v%10);
}
int main(){
    for (auto v : count(32,32,28)) { print(v); std::cout<<'\n'; }
}
