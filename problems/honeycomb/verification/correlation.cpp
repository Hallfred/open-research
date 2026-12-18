// Even-column monomer covariances at separations 3, 5 and 7. See bridges.md.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>

using U = std::uint64_t;
using Wide = unsigned __int128;
constexpr U Q = U(1) << 40;
constexpr int depth = 30, side = 2*depth+3;
bool removed[side][side]{};

struct Bounds {
    U left, right;
};
struct Node {
    Bounds vacancy;
    std::array<Bounds, 3> mass;
};

Node visit(int x, int y, int level) {
    if (level == depth) {
        // Neither target has even parity. Omitted extensions weigh <= R(1-R).
        return {{Q/3, Q}, {{{0,Q/4},{0,Q/4},{0,Q/4}}}};
    }
    int i = x+depth+1, j = y+depth+1;
    removed[i][j] = true;
    U lo = Q, hi = Q;
    Node out{};
    if (x%2 == 0 && y >= 3 && y <= 7 && y%2) out.mass[(y-3)/2] = {Q,Q};
    for (int dx : {-1,0,1}) {
        int dy = dx ? 0 : 1-2*(level%2);
        if (removed[i+dx][j+dy]) continue;
        Node child = visit(x+dx,y+dy,level+1);
        lo += child.vacancy.left;
        hi += child.vacancy.right;
        for (int k = 0; k < 3; ++k) {
            out.mass[k].left += child.mass[k].left;
            out.mass[k].right += child.mass[k].right;
        }
    }
    removed[i][j] = false;
    const Wide square = Wide(Q)*Q;
    U a = square/hi, b = (square+lo-1)/lo;
    out.vacancy = {a,b};
    for (auto& m : out.mass) {
        m.left = Wide(a)*a*m.left/square;
        Wide upper = (Wide(b)*b*m.right+square-1)/square;
        m.right = upper < b ? U(upper) : b;
        if (m.left > m.right) throw std::logic_error("invalid mass interval");
    }
    return out;
}

int main() {
    auto root = visit(0,0,0);
    for (int k = 0; k < 3; ++k)
        std::cout << 3+2*k << ' ' << root.mass[k].left << ' '
                  << root.mass[k].right << ' ' << Q << '\n';
    if (Wide(1000000)*1000000*root.mass[2].left <=
        Wide(133893)*133893*root.mass[1].right) return 1;
}
