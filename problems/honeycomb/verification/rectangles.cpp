// Finite-lattice expansion independent of moments.cpp. See proof.md.
// Intentional unsigned wraparound. The default is a direct 128-bit lift.
// RESIDUES_ONLY emits 64-bit residues for comparison with strips.cpp.
#include <cstdint>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>

#ifndef ORDER
#define ORDER 28
#endif
constexpr int K = ORDER;
#ifdef RESIDUES_ONLY
static_assert(8 <= K && K <= 48);
using U = std::uint64_t;
#else
static_assert(8 <= K && K <= 42);
using U = unsigned __int128;
#endif
using Poly = std::array<U, K+1>;

// A bit per edge crossing the cut, labelled by its unprocessed endpoint.
// Even edges sharing a future endpoint have distinct bits.
Poly partition(int m, int n, int phase, bool by_row) {
    auto index = [=](int i, int j) { return by_row ? i*n+j : j*m+i; };
    std::vector<int> ends;
    std::vector<Poly> dp(1), next;
    dp[0][0] = 1;
    for (int v=0; v<m*n; ++v) {
        int i = by_row ? v/n : v%m;
        int j = by_row ? v%n : v/m;
        std::vector<int> future;
        unsigned incoming = 0;
        for (unsigned b=0; b<ends.size(); ++b) {
            if (ends[b]==v) incoming |= 1u<<b;
            else future.push_back(ends[b]);
        }
        unsigned carried = 1u << future.size();
        if (j+1<n) future.push_back(index(i,j+1));
        if (i+1<m && (i+j)%2==phase) future.push_back(index(i+1,j));
        if (future.size()>18) throw std::logic_error("cut too wide");
        next.assign(1u<<future.size(), Poly{});

        unsigned old = 0;
        for (unsigned mask=0; mask<carried; ++mask) {
            // old is mask with zeros inserted at the incoming positions.
            // No outgoing dimer: monomer, or exactly one incoming edge.
            next[mask] = dp[old];
            for (unsigned bits=incoming; bits; bits &= bits-1) {
                const auto& src = dp[old | (bits & -bits)];
                for (int k=0; k<=K; ++k) next[mask][k] += src[k];
            }
            // One outgoing dimer requires no incoming dimer.
            for (unsigned bit=carried; bit<next.size(); bit*=2)
                for (int k=1; k<=K; ++k) next[mask|bit][k] = dp[old][k-1];
            old = ((old | incoming)+1) & ~incoming;
        }
        dp.swap(next);
        ends.swap(future);
    }
    if (!ends.empty() || dp[0][0]!=1) throw std::logic_error("invalid partition");
    return dp[0];
}

Poly density(const Poly& z) {
    Poly d{}; // z(t) d(t) = t z'(t)
    for (int k=1; k<=K; ++k) {
        d[k] = k*z[k];
        for (int j=1; j<k; ++j) d[k] -= z[j]*d[k-j];
    }
    return d;
}

void print(U x) {
    if (x>=10) print(x/10);
    std::cout << int(x%10);
}

int main() {
    for (auto [m,n,count] : {std::array{1,2,2}, {2,3,18}, {2,5,148}, {4,4,2679}}) {
        auto z = partition(m,n,0,true);
        U total = 0;
        for (U c : z) total += c;
        if (total!=U(count) || z!=partition(m,n,0,false))
            throw std::logic_error("small box mismatch");
    }
    Poly sum{};
    constexpr int weights[] = {1,-3,3,-1};
    for (int r=0; r<4; ++r) {
        int s = K+2-r;
        for (int m=1; m<s; ++m) {
            int n = s-m;
            for (int phase : {0,1}) {
                auto d = density(partition(m,n,phase,n<=2*m));
                for (int k=1; k<=K; ++k) sum[k] += weights[r]*d[k];
            }
        }
    }
    std::cout << "1\n";
    for (int k=1; k<=K; ++k) {
        U moment = k%2 ? sum[k] : -sum[k];
#ifndef RESIDUES_ONLY
        if (moment > (U(1) << (3*k))) throw std::logic_error("support violation");
#endif
        print(moment);
        std::cout << '\n';
    }
}
