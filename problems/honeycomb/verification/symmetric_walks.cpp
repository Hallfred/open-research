// Walk-tree check on the two layers a+b+c in {0,1} of the cubic grid.
// At depths 0 and 1 the stabiliser of the prefix permutes all children.
#include <array>
#include <iostream>

constexpr int K = 32;
using Integer = unsigned __int128;
using Series = std::array<Integer,K+1>;
using Site = std::array<int,3>;
bool visited[2*K+1][2*K+1][2*K+1];

bool& marked(const Site& p) {
    return visited[K+p[0]][K+p[1]][K+p[2]];
}

// Only coefficients 0 through remaining depth are written and read.
void returns(Site p, int depth, int previous, Series& out) {
    out[0] = 1;
    if (depth == K) return;
    marked(p) = true;
    Series sum, child;
    const int remaining = K-depth;
    for (int j=0; j<remaining; ++j) sum[j] = 0;
    for (int axis=0; axis<3; ++axis) {
        if (axis == previous) continue; // would immediately reverse
        Site q = p;
        q[axis] += depth%2 ? -1 : 1;
        if (marked(q)) continue;
        returns(q,depth+1,axis,child);
        const int multiplicity = depth<2 ? 3-depth : 1;
        for (int j=0; j<remaining; ++j) sum[j] += multiplicity*child[j];
        if (depth<2) break;
    }
    marked(p) = false;
    for (int k=1; k<=remaining; ++k) {
        out[k] = sum[k-1];
        for (int j=1; j<k; ++j) out[k] += out[j]*sum[k-1-j];
    }
}

void print(Integer x) {
    if (x>=10) print(x/10);
    std::cout << int(x%10);
}

int main() {
    Series root;
    returns({0,0,0},0,-1,root);
    for (auto x : root) {
        print(x);
        std::cout << '\n';
    }
}
