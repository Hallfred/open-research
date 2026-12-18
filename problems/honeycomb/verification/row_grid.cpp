// Local vacancy intervals for the reverse enumeration in path_audit.py.
// Negative first run. Coordinates are relative to the incoming site.
#include <cstdint>
#include <cstdlib>
#include <algorithm>

namespace {
constexpr unsigned unit = 1u << 25;
constexpr std::uint64_t square = std::uint64_t(unit)*unit;
enum Cell : unsigned char { open, deleted, unknown };
struct Interval { unsigned low, high; };

struct Grid {
    Cell cells[25][129]{};

    Cell& at(int x, int y) { return cells[y+12][x+64]; }

    Interval vacancy(int x, int y, int depth) {
        Cell& here = at(x,y);
        if (here == deleted) return {0,0};
        if (here == unknown) return {0,unit};
        if (depth == 0) return {unit/3,unit};
        here = deleted;
        auto a = vacancy(x-1,y,depth-1);
        auto b = vacancy(x+1,y,depth-1);
        auto c = vacancy(x,y+((x+y)%2 ? 1 : -1),depth-1);
        here = open;
        unsigned small = unit+a.low+b.low+c.low;
        unsigned large = unit+a.high+b.high+c.high;
        return {unsigned(square/large),unsigned((square+small-1)/small)};
    }
};
}

// Return consecutive lower and upper numerators. The history is in
// chronological order and right-aligned with zero for missing runs.
extern "C" int grid_row(int a, int b, int c, int run, int seam, int start,
                        std::uint32_t* result) {
    if (!run || std::abs(run)>17 || seam<1 || seam>12 ||
        std::abs(start)>44 || std::abs(a)+std::abs(b)+std::abs(c)>19)
        return 0;
    Grid grid;
    int x = -a-b-c, y = -3;
    for (int k : {a,b,c}) {
        if (k) {
            for (int u = std::min(x,x+k); u <= std::max(x,x+k); ++u)
                grid.at(u,y) = deleted;
            x += k;
        }
        ++y;
    }
    for (int i = -64; i <= 64; ++i) {
        if (a) grid.at(i,-4) = unknown;
        if (seam > 4) grid.at(i,seam) = unknown;
        else {
            grid.at(i,seam+1) = unknown;
            if (i < start-1) grid.at(i,seam) = unknown;
            if (i == start-1 || i == start) grid.at(i,seam) = deleted;
        }
    }
    for (int j = 0; j <= std::abs(run); ++j) {
        x = run < 0 ? -j : j;
        auto bounds = grid.vacancy(x,0,11);
        result[2*j] = bounds.low;
        result[2*j+1] = bounds.high;
        grid.at(x,0) = deleted;
    }
    return 1;
}
