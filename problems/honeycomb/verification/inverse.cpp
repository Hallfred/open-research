// Invert all single-edge marginals simultaneously in Z/(2^64)[[p]].
// Each finite graph uses its own edge activities. See inverse.md.
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

#ifndef ORDER
#define ORDER 48
#endif
constexpr int K = ORDER;
static_assert(6 <= K && K <= 58);
using Word = std::uint64_t;
using Series = std::array<Word,K>;  // degrees 0 through K-1

struct Edge {
    int u, v, axis;
    Series activity{}, derivative{}; // z_e/p and partial_e Z
};

struct Arc {
    int source, target, edge;  // edge = -1 means unit weight
};

struct Node {
    Series prefix{}, suffix{};
};

struct Network {
    std::vector<int> degree;
    std::vector<Edge> edges;
    std::vector<Arc> arcs;
    std::vector<Node> nodes;

    Network(int rows, int cols, int phase) : degree(rows*cols) {
        // A state marks future vertices already occupied. Bit 0 is the
        // vertex being processed. Keep only reachable states at each cut.
        bool by_row = cols <= 2*rows;
        int width = by_row ? cols : rows;
        int count = 1;
        std::map<Word,int> current{{0,0}};
        for (int u=0; u<rows*cols; ++u) {
            int i = by_row ? u/cols : u%rows;
            int j = by_row ? u%cols : u/rows;
            bool down = (i+j)%2 == phase;
            int first = int(edges.size());
            auto add = [&](int v, int axis) {
                edges.push_back({u,v,axis});
                ++degree[u];
                ++degree[v];
            };
            if (j+1<cols) add(u+(by_row ? 1 : width), down ? 0 : 1);
            if (down && i+1<rows) add(u+(by_row ? width : 1), 2);

            std::map<Word,int> next;
            for (auto [mask,source] : current) {
                auto connect = [&](Word occupied, int edge) {
                    auto [it,fresh] = next.emplace(occupied>>1,count);
                    if (fresh) ++count;
                    arcs.push_back({source,it->second,edge});
                };
                connect(mask,-1);
                if (mask & 1) continue;
                for (int e=first; e<int(edges.size()); ++e) {
                    Word bit = Word(1) << (edges[e].v-u);
                    if (!(mask & bit)) connect(mask|bit,e);
                }
            }
            current.swap(next);
        }
        if (current.size()!=1 || current.begin()->first!=0)
            throw std::logic_error("nonempty final mask");
        nodes.resize(count);
    }

    static Word product(const Series& a, const Series& b, int k) {
        Word result = 0;
        for (int i=0; i<=k; ++i) result += a[i]*b[k-i];
        return result;
    }

    void solve() {
        nodes.front().prefix[0] = nodes.back().suffix[0] = 1;
        for (int k=0; k<K; ++k) {
            // Every selected edge has weight p times its activity series.
            for (auto [s,t,e] : arcs)
                nodes[t].prefix[k] += e<0 ? nodes[s].prefix[k] :
                    product(nodes[s].prefix,edges[e].activity,k-1);
            for (auto it=arcs.rbegin(); it!=arcs.rend(); ++it) {
                auto [s,t,e] = *it;
                nodes[s].suffix[k] += e<0 ? nodes[t].suffix[k] :
                    product(nodes[t].suffix,edges[e].activity,k-1);
                if (e>=0)
                    edges[e].derivative[k] += product(nodes[s].prefix,nodes[t].suffix,k);
            }
            Word z = nodes.back().prefix[k];
            if (z!=nodes.front().suffix[k] || (k==0 && z!=1))
                throw std::logic_error("partition disagreement");
            for (auto& edge : edges) {
                if (edge.derivative[0]!=1) throw std::logic_error("invalid derivative");
                // (z_e/p) partial_e Z = Z. The current unknown is still zero.
                edge.activity[k] = z-product(edge.activity,edge.derivative,k);
            }
        }
    }

    std::array<Series,3> corrections() const {
        std::array<Series,3> result{};
        for (const auto& e : edges) {
            auto& sum = result[e.axis];
            int a = degree[e.u], b = degree[e.v];
            for (int k=0; k<K; ++k) {
                sum[k] += e.activity[k];
                if (k>=1) sum[k] -= (a+b)*e.activity[k-1];
                if (k>=2) sum[k] += a*b*e.activity[k-2];
            }
            --sum[0];
            ++sum[1];
        }
        return result;
    }
};

using Corrections = std::array<Series,3>;

Corrections compute(int m, int n, int phase) {
    Network graph(m,n,phase);
    graph.solve();
    return graph.corrections();
}

void print(const Corrections& values) {
    for (const auto& series : values) {
        for (Word c : series) std::cout << c << ' ';
        std::cout << '\n';
    }
}

int main() {
    for (int m=1; m<=K/2+1; ++m) {
        for (int n=1; m+n<=K/2+2; ++n) {
            auto first = compute(m,n,0);
            print(first);
            // Either reflection interchanges the two horizontal axes
            // when it also reverses the vertical-edge parity test.
            if (m%2==1 || n%2==0) {
                std::swap(first[0],first[1]);
                print(first);
            } else {
                print(compute(m,n,1));
            }
        }
    }
}
