// Exact walk-tree returns with a bounded cache of reachable neighbourhoods.
// The cache never relies on hash uniqueness. See proof.md.
#include <array>
#include <cstdint>
#include <iostream>

#ifndef ORDER
#define ORDER 42
#endif
constexpr int K = ORDER;
static_assert(12 <= K && K <= 42 && K%2 == 0);
using U = unsigned __int128;
using Series = std::array<U,K+1>;

// Coordinates of each layer are (a,b), with c determined by parity.
// Store a*64+b. In K steps each coordinate changes by at most K/2.
constexpr int origin = 32*64+32;
constexpr int step[] = {64,1,0};
int path[K+1];
bool visited[2][4096];

struct Region {
    U even, odd;
    bool operator==(const Region&) const = default;
};

template<int R, unsigned Bits>
class Cache {
    static constexpr int width = R+1;
    static_assert(R%2 == 0 && width*width <= 128 && R*3 < 32);
    struct Entry {
        Region region;
        std::uint32_t counts[R];
    };
    std::array<Entry,1u<<Bits> entries{};
    U pixel[8192]{};
public:
    Cache() {
        for (int a=-R/2; a<=R/2; ++a)
            for (int b=-R/2; b<=R/2; ++b)
                pixel[4096+a*64+b] = U(1) << ((a+R/2)*width + b+R/2);
    }

    Region reachable(int depth) const {
        const U* relative = pixel + (4096-path[depth]);
        U blocked_even = 0, blocked_odd = 0;
        for (int j=0; j<depth; j+=2) {
            blocked_even |= relative[path[j]];
            blocked_odd |= relative[path[j+1]];
        }
        U even = U(1) << (width*width/2), odd = 0;
        for (int k=0; k<R/2; ++k) {
            odd |= (even | (even << 1) | (even << width)) & ~blocked_odd;
            even |= (odd | (odd >> 1) | (odd >> width)) & ~blocked_even;
        }
        return {even,odd};
    }

    Entry& slot(Region key) {
        auto fold = [](U x) { return std::uint64_t(x) ^ std::uint64_t(x>>64); };
        std::uint64_t a = fold(key.even)*0x9e3779b97f4a7c15ULL;
        std::uint64_t b = fold(key.odd)*0xd6e8feb86659fd93ULL;
        return entries[(a^b)>>(64-Bits)];
    }

    template<typename Compute>
    void get(int depth, Series& out, Compute compute) {
        Region key = reachable(depth);
        auto& entry = slot(key);
        if (entry.region == key) {
            out[0] = 1;
            for (int i=1; i<=R; ++i) out[i] = entry.counts[i-1];
        } else {
            compute();
            entry.region = key;
            for (int i=1; i<=R; ++i) entry.counts[i-1] = std::uint32_t(out[i]);
        }
    }
};

Cache<10,20> outer;
Cache<6,15> inner;

void returns(int depth, int previous, Series& out);

void expand(int depth, int previous, Series& out) {
    int remaining = K-depth;
    out[0] = 1;
    if (!remaining) return;
    Series children, child;
    for (int i=0; i<remaining; ++i) children[i] = 0;
    const int layer = depth%2;
    visited[layer][path[depth]] = true;
    for (int axis=0; axis<3; ++axis) {
        if (axis==previous) continue;
        const int next = path[depth] + (layer ? -step[axis] : step[axis]);
        if (visited[1-layer][next]) continue;
        path[depth+1] = next;
        returns(depth+1,axis,child);
        const int multiplicity = depth < 2 ? 3-depth : 1;
        for (int i=0; i<remaining; ++i) children[i] += multiplicity*child[i];
        if (depth < 2) break;
    }
    visited[layer][path[depth]] = false;
    for (int k=1; k<=remaining; ++k) {
        out[k] = children[k-1];
        for (int j=1; j<k; ++j) out[k] += out[j]*children[k-1-j];
    }
}

void returns(int depth, int previous, Series& out) {
    auto compute = [&]() { expand(depth,previous,out); };
    switch (K-depth) {
        case 10: outer.get(depth,out,compute); break;
        case 6: inner.get(depth,out,compute); break;
        default: compute();
    }
}

void print(U x) {
    if (x>=10) print(x/10);
    std::cout << int(x%10);
}

int main() {
    path[0] = origin;
    Series root;
    returns(0,-1,root);
    for (auto x : root) {
        print(x);
        std::cout << '\n';
    }
}
