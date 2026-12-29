// Exact weighted average for the current positive rotation-quotient witness.
// Called with the audited inputs. The 8 sums are base-2^32 digits
// before carrying. No digit sum exceeds (2^32-1) * 2^(2r) < 2^60.
#pragma once

namespace paired {
struct Accumulator {
    std::uint64_t sums[8]{};
    void add(int period, Word a, Word b) {
        auto p = audit::product(a, b);
        for (int i = 0; i < 8; ++i) sums[i] += std::uint64_t(period)*p[i];
    }
    void print() const {
        for (auto x : sums) std::cout << ' ' << x;
    }
};

template<class Quotient>
void append(const Quotient& q, const Table& v, Table& t, Table& work) {
    Accumulator den, lo, hi;
    auto dot = [&](const Table& image, Accumulator& result) {
        for (int y : q.rows) {
            int period = 1;
            while (q.rotate(y, period) != y) ++period;
            for (int x = 0; x < q.n; ++x) {
                // Q sends a mask (x,y) to (Ry,x), ordered even then odd.
                // Evaluating v at Q(x,y) coincides with Qv by Q^2 invariance.
                int i = q.index(y, x), j = q.index(x, q.rotate(y, 1));
                result.add(period, v[j], image[i]);
            }
        }
    };
    if (v[0] != *std::max_element(v.begin(),v.end()))
        throw std::runtime_error("empty mask is not maximal");
    dot(v, den);
    // Split v into two 57-bit words. Each pass is linear and exact.
    // Three transforms grow by at most 2^(3r), so <2^99 per limb.
    for (int k : {0, 57}) {
        for (size_t i = 0; i < v.size(); ++i) t[i] = (v[i] >> k) & ((Word(1)<<57)-1);
        q.transform(t, false);
        q.gather(t, work, Quotient::Even);
        q.transform(work, false);
        q.gather(work, t, Quotient::Difference);
        q.transform(t, true);
        q.gather(t, work, Quotient::Next);
        dot(work, k ? hi : lo);
    }
    den.print();
    lo.print();
    hi.print();
}
} // namespace paired
