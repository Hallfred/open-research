// Independently check the last column by subset sums. The input witness
// may be any positive table with the stated rotational symmetry.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <stdexcept>
#include <vector>

namespace audit {
using U = unsigned __int128;
using Values = std::vector<U>;

inline void require(bool condition) {
    if (!condition) throw std::runtime_error("necklace audit failed");
}

// Compare a*b to c*d using ordinary base-2^32 multiplication.
inline auto product(U a, U b) {
    std::array<std::uint32_t, 8> digits{};
    for (int i = 0; i < 4; ++i) {
        std::uint64_t carry = 0;
        for (int j = 0; j < 4; ++j) {
            carry += std::uint64_t(std::uint32_t(a >> (32*i))) *
                     std::uint32_t(b >> (32*j)) + digits[7-i-j];
            digits[7-i-j] = std::uint32_t(carry);
            carry >>= 32;
        }
        digits[3-i] = carry;
    }
    return digits;
}

inline void check(int r, const Values& w, const Values& image, Values& scratch,
                  int s, U m, int t, U n, int low, int high) {
    const int count = 1 << r;
    auto right = [=](int a) { return a/2 + (a%2)*(count/2); };
    // Discover orbits by following right rotations from each unseen word.
    std::vector<int> base(count, -1), back(count), reps;
    for (int a = 0; a < count; ++a) {
        if (base[a] >= 0) continue;
        int b = a, j = 0;
        do {
            base[b] = int(reps.size()) * count;
            back[b] = j;
            b = right(b);
            ++j;
        } while (a != b);
        reps.push_back(a);
    }
    require(w.size() == reps.size()*count && image.size() == w.size());
    auto lookup = [&](int a, int b) {
        int k = back[a];
        return base[a] + (((b << k) | (b >> (r-k))) % count);
    };
    // Check all redundant entries, including the constant outer words.
    for (int a : reps) {
        int b = right(a), period = 1;
        while (b != a) {
            b = right(b);
            ++period;
        }
        if (period == r) continue;
        for (int j = 0; j < count; ++j) {
            int k = ((j << period) | (j >> (r-period))) % count;
            require(w[base[a]+j] == w[base[a]+k]);
            require(image[base[a]+j] == image[base[a]+k]);
        }
    }
    Values f(count), second(w.size());
    auto disjoint = [&]() {
        for (int bit = 1; bit < count; bit *= 2)
            for (int i = 0; i < count; ++i)
                if (i & bit) f[i] += f[i-bit];
        std::reverse(f.begin(), f.end());
    };
    U min1 = ~U(0), min2 = ~U(0);
    for (int y : reps) {
        for (int x = 0; x < count; ++x) {
            f[x] = w[base[y]+x];
            require(f[x] && (f[x] >> 114) == 0);
        }
        disjoint();
        for (int x = 0; x < count; ++x) {
            scratch[base[y]+x] = f[x] >> s;
            require((scratch[base[y]+x] >> 114) == 0);
            min1 = std::min(min1, f[x] >> s);
        }
    }
    for (int x : reps) {
        for (int y = 0; y < count; ++y) f[y] = scratch[lookup(y,x)];
        disjoint();
        for (int y = 0; y < count; ++y) {
            U z = f[y] >> t;
            require((z >> 114) == 0);
            min2 = std::min(min2, z);
            second[base[x]+y] = z;
        }
    }
    require(min1 == m && min2 == n && m && n);
    // Sum over allowed vertical dimers. Compare in the inverse rotation.
    for (int diff : reps) {
        for (int x = 0; x < count; ++x) f[x] = second[lookup(x, x^diff)];
        for (int bit = 1; bit < count; bit *= 2)
            for (int x = 0; x < count; ++x)
                if (!((diff | x) & bit)) f[x] += f[x+bit];
        for (int x = 0; x < count; ++x)
            require(image[lookup(right(x), x^diff)] == f[x]);
    }
    for (int i = 0; i < int(w.size()); ++i) {
        require(product(image[low], w[i]) <= product(image[i], w[low]));
        require(product(image[i], w[high]) <= product(image[high], w[i]));
    }
}
} // namespace audit
