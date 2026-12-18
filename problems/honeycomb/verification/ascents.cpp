// Bounds on reaching the next row before stopping. See ascents.md.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using U = std::uint64_t;
using Wide = unsigned __int128;
using Word = std::vector<int>;
constexpr U Q = U(1) << 40;
constexpr Wide square = Wide(Q)*Q;
#ifdef SMALL_EXAMPLE
constexpr int depth = 8, budget = 6;
#else
constexpr int depth = 20, budget = 14;
#endif
constexpr int side = 2*depth+3;
static_assert(depth > budget && budget%2 == 0);
struct Bounds { U lo, hi; };
using Mass = std::array<Bounds, budget+1>;
bool past[side][side];
int floor_row;
U residual;

bool& marked(int x, int y) {
    return past[depth+1+x][depth+1+y];
}

Bounds visit(int x, int y, int d, bool dipped, Mass* sums) {
    // A null output asks only for vacancy, after a first arrival.
    bool& site = marked(x,y);
    if (site) return {0,0};
    if (y < floor_row) {
        if (sums) (*sums)[0].hi += residual;
        return {0,Q};
    }
    if (sums && y == 1) {
        auto r = visit(x,y,d,false,nullptr);
        int slot = dipped || std::abs(x) >= budget ? 0 : (x+budget+1)/2;
        (*sums)[slot].lo += r.lo;
        (*sums)[slot].hi += r.hi;
        return r;
    }
    if (d == depth) {
        if (sums) (*sums)[0].hi += Q/4;
        return {Q/3,Q};
    }
    site = true;
    Mass children;
    if (sums) children.fill({0,0});
    Mass* out = sums ? &children : nullptr;
    auto a = visit(x-1,y,d+1,dipped,out);
    auto b = visit(x+1,y,d+1,dipped,out);
    int z = y+((x+y)%2 ? 1 : -1);
    auto c = visit(x,z,d+1,dipped || z < 0,out);
    site = false;
    U small = Q+a.lo+b.lo+c.lo, large = Q+a.hi+b.hi+c.hi;
    Bounds r{U(square/large), U((square+small-1)/small)};
    if (sums) {
        // Internal mass includes the current vacancy. The starting
        // site instead returns the hit probability itself.
        Wide left = Wide(r.lo)*(d ? r.lo : Q);
        Wide right = Wide(r.hi)*(d ? r.hi : Q);
        for (int i = 0; i <= budget; ++i) {
            if (!children[i].hi) continue;
            U low = left*children[i].lo/square;
            U high = (right*children[i].hi+square-1)/square;
            high = std::min(high, d ? r.hi : Q);
            if (low > high) throw std::logic_error("inverted interval");
            (*sums)[i].lo += low;
            (*sums)[i].hi += high;
        }
    }
    return r;
}

void row(const Word& runs, int remaining) {
    for (auto& line : past) std::fill_n(line, side, false);
    marked(0,-1) = true; // incoming vertical edge, even with empty memory
    int x = 0;
    floor_row = 0;
    for (int run : runs) {
        --floor_row;
        for (int i = std::min(x,x-run); i <= std::max(x,x-run); ++i)
            marked(i,floor_row) = true;
        x -= run;
    }
    // Unknown vertex below memory. After one step at least 2k+3
    // further steps are necessary, k the number of stored runs.
    residual = (Q+5)/6;
    for (int i = floor_row; i <= 0; ++i) residual = (27*residual+99)/100;
    Mass totals{};
    visit(0,0,0,false,&totals);
    std::cout << runs.size();
    for (int run : runs) std::cout << ' ' << run;
    for (auto pair : totals) std::cout << ' ' << pair.lo << ' ' << pair.hi;
    std::cout << '\n';
    for (int cost = 2; cost <= remaining; cost += 2) {
        for (int k : {1-cost, cost-1}) {
            Word next = runs;
            next.push_back(k);
            row(next, remaining-cost);
        }
    }
}
}

int main() {
    std::cout << depth << ' ' << budget << ' ' << Q << '\n';
    row({}, budget);
}
