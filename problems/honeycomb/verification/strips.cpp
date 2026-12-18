// Finite-lattice residues. Process one row or column at a time, reusing
// the free-boundary count at each prefix. See proof.md for the lifting step.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

#ifndef ORDER
#define ORDER 48
#endif
constexpr int K = ORDER;
static_assert(8 <= K && K <= 48);
using Word = std::uint64_t;
using Poly = std::array<Word,K+1>;

void accumulate(Poly& total, const Poly& z, int perimeter) {
    if (z[0]!=1) throw std::logic_error("missing empty matching");
    constexpr int weights[] = {1,-3,3,-1};
    // Power sums of the squared positive roots by Newton's identities.
    Poly p{};
    for (int k=1; k<=K; ++k) {
        p[k] = (k%2 ? k : -k)*z[k];
        for (int i=1; i<k; ++i)
            p[k] += (i%2 ? z[i] : -z[i])*p[k-i];
        total[k] += weights[K+2-perimeter]*p[k];
    }
}

void sweep(Poly& total, int width, bool columns, int phase) {
    // Bit 0 is the edge along the current line. Higher bits are a FIFO
    // of edges between lines in the order of their destination vertices.
    std::vector<Poly> current(2), next;
    current[0][0] = 1;
    for (int line=0; line<K+2-width; ++line) {
        for (int pos=0; pos<width; ++pos) {
            bool down = (line+pos)%2 == phase;
            bool pop = line>0 && (columns || !down);
            bool push = columns || down;
            bool along = pos+1<width && (!columns || down);
            auto rest = current.size() >> (1+pop);
            if (!rest || rest>(1u<<17)) throw std::logic_error("queue size");
            next.resize(rest << (1+push));
            for (std::size_t q=0; q<rest; ++q) {
                auto i = q << (1+pop);
                auto j = q << 1;
                const auto& free = current[i];
                // No outgoing edge. Allow zero or exactly one incoming.
                for (int k=0; k<=K; ++k)
                    next[j][k] = free[k]+current[i+1][k]+(pop ? current[i+2][k] : 0);
                // An outgoing edge needs both inputs free.
                next[j+1][0] = 0;
                if (along) {
                    for (int k=1; k<=K; ++k) next[j+1][k] = free[k-1];
                } else {
                    next[j+1].fill(0);
                }
                if (push) {
                    auto b = j+2*rest;
                    next[b][0] = 0;
                    for (int k=1; k<=K; ++k) next[b][k] = free[k-1];
                    next[b+1].fill(0);
                }
            }
            current.swap(next);
        }
        const int s = width+line+1;
        if (s>=K-1 && (columns || line+1>(K+2)/3))
            accumulate(total,current[0],s);
    }
}

int main() {
    Poly total{};
    constexpr int split = (K+2)/3;
    for (int phase : {0,1}) {
        for (int m=1; m<=split; ++m) sweep(total,m,true,phase);
        for (int n=1; n<=K+1-split; ++n) sweep(total,n,false,phase);
    }
    total[0] = 1;
    for (auto word : total) std::cout << word << '\n';
}
