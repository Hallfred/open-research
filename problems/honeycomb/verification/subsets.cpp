// Second cylinder replay. Check supplied fractions by subset sums and
// Euclidean division. Do not use the production kernel or wide products.
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = unsigned __int128;

Integer read_positive() {
    std::string s;
    std::cin >> s;
    Integer x = 0;
    for (char c : s) {
        if (c < '0' || c > '9' || x > (~Integer(0) - (c-'0')) / 10)
            throw std::invalid_argument("bad integer");
        x = 10*x + (c-'0');
    }
    if (!x) throw std::invalid_argument("missing or zero integer");
    return x;
}

// Sign of a/b - c/d. Reciprocating nonzero remainders reverses order.
int compare(Integer a, Integer b, Integer c, Integer d) {
    int sign = 1;
    for (;;) {
        if (a/b != c/d) return a/b < c/d ? -sign : sign;
        a %= b;
        c %= d;
        if (!a || !c) return a == c ? 0 : (a ? sign : -sign);
        std::swap(a, b);
        std::swap(c, d);
        sign = -sign;
    }
}

int main() {
    int h;
    if (!(std::cin >> h) || h < 4 || h > 24 || h % 2) return 1;
    const Integer a = read_positive(), b = read_positive();
    const Integer c = read_positive(), d = read_positive();
    const int n = 1 << h;
    std::vector<Integer> v(n, Integer(1) << 99), f;
    for (int step = 0; step <= 36; ++step) {
        f = v;
        // Sum over incoming subsets, then over internal vertical edges.
        for (int s = 1; s < n; s *= 2)
            for (int start = s; start < n; start += 2*s)
                for (int i = start; i < start+s; ++i)
                    f[i] += f[i-s];
        for (int s = 1; s < n; s *= 4)
            for (int start = 3*s; start < n; start += 4*s)
                for (int i = start; i < start+s; ++i)
                    f[i] += f[i-3*s];
        if (step == 36) break;
        int shift = 0;
        while ((f.back() >> shift) >= (Integer(1) << 100)) ++shift;
        for (int i = 0; i < n; ++i) {
            const int rotated = i/2 + (i%2)*(n/2);
            v[rotated] = f[n-1-i] >> shift;
        }
    }
    bool hit_lower = false, hit_upper = false;
    for (int i = 0; i < n; ++i) {
        const Integer x = f[n-1-i], y = v[i/2 + (i%2)*(n/2)];
        if (!x || !y) return 1;
        const int l = compare(x, y, a, b), u = compare(x, y, c, d);
        if (l < 0 || u > 0) return 1;
        hit_lower |= l == 0;
        hit_upper |= u == 0;
    }
    if (!hit_lower || !hit_upper) return 1;
    std::cout << "Subset sums agree at height " << h << '\n';
}
