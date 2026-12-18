// Exact component ratios for a honeycomb cylinder. See cylinders.md.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using Word = unsigned __int128;
using Half = std::uint64_t;

// Return (high, low) of the full product, ordered for lexicographic comparison.
std::pair<Word, Word> product(Word a, Word b) {
    const Word a0 = Half(a), a1 = a >> 64, b0 = Half(b), b1 = b >> 64;
    const Word p = a0 * b0;
    const Word t = a1 * b0 + (p >> 64);
    const Word u = a0 * b1 + Half(t);
    return {a1 * b1 + (t >> 64) + (u >> 64), (u << 64) | Half(p)};
}

std::string decimal(Word x) {
    std::string s;
    do {
        s += char('0' + x % 10);
        x /= 10;
    } while (x);
    return {s.rbegin(), s.rend()};
}

// One vertical pair on every assignment of the other bits.
void pair_step(Word& a, Word& b, Word& c, Word& d) {
    const Word empty = a;
    a = 2 * a + b + c + d;
    b += empty;
    c += empty;
    std::swap(b, c);
    d = empty;
}

// phase 0 groups (0,1), (2,3), ... . Phase 1 wraps around from h-1 to 0.
void column(std::vector<Word>& x, int h, int phase) {
    const unsigned size = x.size();
    for (int j = phase; j + 1 < h; j += 2) {
        const unsigned s = 1u << j;
        for (unsigned start = 0; start < size; start += 4*s)
            for (unsigned i = start; i < start + s; ++i)
                pair_step(x[i], x[i+s], x[i+2*s], x[i+3*s]);
    }
    if (phase)
        for (unsigned i = 0; i < size/2; i += 2)
            pair_step(x[i], x[i+1], x[i+size/2], x[i+size/2+1]);
}

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    int h = 0;
    for (int i = 4; i <= 24; i += 2)
        if (std::to_string(i) == argv[1]) h = i;
    if (!h) return 1;
    const unsigned size = 1u << h;
    // Witness recipe only. The row sum per pair is at most five.
    std::vector<Word> v(size, Word(1) << 99);
    for (int step = 0; step < 36; ++step) {
        column(v, h, step % 2);
        const Word largest = *std::max_element(v.begin(), v.end());
        const int shift = std::bit_width(Half(largest >> 64)) + 64 - 100;
        if (shift < 0 || shift > 28) return 1;
        for (auto& w : v) w >>= shift;
    }
    auto x = v;
    column(x, h, 0);
    // (Q^{-1} C v)[i] = x[Q i], with Q rotating the mask left by one.
    auto numerator = [&](unsigned i) {
        return x[((2*i) % size) | (i >> (h-1))];
    };
    unsigned low = 0, high = 0;
    for (unsigned i = 0; i < size; ++i) {
        if (!v[i] || !numerator(i)) return 1;
        if (product(numerator(i), v[low]) < product(numerator(low), v[i])) low = i;
        if (product(numerator(i), v[high]) > product(numerator(high), v[i])) high = i;
    }
    std::cout << h;
    for (auto i : {low, high})
        std::cout << ' ' << decimal(numerator(i)) << ' ' << decimal(v[i]);
    std::cout << '\n';
}
