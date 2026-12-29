// Rotation quotient of the one-column honeycomb transfer. See necklaces.md.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include "check_necklaces.hpp"

using Word = unsigned __int128;
using Table = std::vector<Word>;
constexpr int bits = 114;

std::string decimal(Word x) {
    std::string result;
    do {
        result += char('0' + x % 10);
        x /= 10;
    } while (x);
    return {result.rbegin(), result.rend()};
}

// Exact comparison by continued fractions.
bool less_ratio(Word a, Word b, Word c, Word d) {
    for (;;) {
        if (a/b != c/d) return a/b < c/d;
        a %= b;
        c %= d;
        if (!a || !c) return !a && c;
        // Reciprocate the positive fractional parts and exchange sides.
        std::swap(a, d);
        std::swap(b, c);
    }
}

struct Scaling {
    int shift;
    Word minimum;
};

Scaling normalize(Table& v) {
    Word largest = 0, smallest = ~Word(0);
    for (Word x : v) {
        largest = std::max(largest, x);
        smallest = std::min(smallest, x);
    }
    const int shift = 64 + int(std::bit_width(std::uint64_t(largest >> 64))) - bits;
    if (shift < 0 || shift > 14 || !(smallest >> shift))
        throw std::runtime_error("invalid scaling");
    for (auto& x : v) x >>= shift;
    return {shift, smallest >> shift};
}

#ifdef PAIRED_PRESSURE
#include "paired.hpp"
#endif

struct Quotient {
    const int r, n;
    std::vector<int> rows, offset, turn;

    int rotate(int mask, int k) const {
        return ((mask << k) & (n-1)) | (mask >> (r-k));
    }

    explicit Quotient(int half) : r(half), n(1 << r), offset(n), turn(n) {
        for (int a = 0; a < n; ++a) {
            int least = a;
            for (int k = 1; k < r; ++k) {
                int image = rotate(a, k);
                if (image < least) {
                    least = image;
                    turn[a] = k;
                }
            }
            if (a == least) {
                offset[a] = int(rows.size()) * n;
                rows.push_back(a);
            } else {
                offset[a] = offset[least];
            }
        }
    }

    int index(int fixed, int varying) const {
        return offset[fixed] + rotate(varying, turn[fixed]);
    }

    // On active bits apply either F(a,b)=(a+b,a) or V(a,b)=(a+b,b).
    void transform(Table& v, bool vertical) const {
        #pragma omp parallel for schedule(static)
        for (int j = 0; j < int(rows.size()); ++j) {
            Word* row = v.data() + j*n;
            for (int s = 1; s < n; s *= 2) {
                if (vertical && (rows[j] & s)) continue;
                for (int start = 0; start < n; start += 2*s) {
                    for (int i = start; i < start+s; ++i) {
                        Word a = row[i];
                        row[i] += row[i+s];
                        if (!vertical) row[i+s] = a;
                    }
                }
            }
        }
    }

    // Pull back the table to (x,y), (x XOR y,x), then (y,x) with Q applied.
    enum Layout { Even, Difference, Next };
    void gather(const Table& src, Table& dst, Layout layout) const {
        #pragma omp parallel for schedule(static)
        for (int j = 0; j < int(rows.size()); ++j) {
            const int a = rows[j];
            for (int b = 0; b < n; ++b) {
                int key;
                if (layout == Even) key = index(b, a);
                else if (layout == Difference) key = index(b, a ^ b);
                else key = index(rotate(a, 1) ^ b, rotate(a, 1));
                dst[j*n+b] = src[key];
            }
        }
    }

    void run() const {
        const int size = int(rows.size()) * n;
        Table v(size, Word(1) << (bits-1)), work(size), witness;
        for (int step = 0; ; ++step) {
            if (step == 40) witness = v;
            transform(v, false);
            Scaling first = normalize(v);
            gather(v, work, Even);
            transform(work, false);
            Scaling second = normalize(work);
            gather(work, v, Difference);
            transform(v, true);
            gather(v, work, Next);
            v.swap(work);
            if (step < 40) {
                normalize(v);
                continue;
            }
            if (std::find(v.begin(), v.end(), Word(0)) != v.end())
                throw std::runtime_error("zero image");
            int low = 0, high = 0;
            for (int i = 1; i < size; ++i) {
                if (less_ratio(v[i], witness[i], v[low], witness[low])) low = i;
                if (less_ratio(v[high], witness[high], v[i], witness[i])) high = i;
            }
            audit::check(r, witness, v, work, first.shift, first.minimum,
                         second.shift, second.minimum, low, high);
            std::cout << 2*r << ' ' << rows.size();
            for (auto s : {first, second})
                std::cout << ' ' << s.shift << ' ' << decimal(s.minimum);
            for (auto i : {low, high})
                std::cout << ' ' << decimal(v[i]) << ' ' << decimal(witness[i]);
#ifdef PAIRED_PRESSURE
            paired::append(*this, witness, v, work);
#endif
            std::cout << '\n';
            return;
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    for (int r = 2; r <= 14; ++r) {
        if (std::to_string(2*r) == argv[1]) {
            Quotient(r).run();
            return 0;
        }
    }
    return 1;
}
