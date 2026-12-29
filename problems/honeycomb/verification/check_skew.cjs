// Independent integer check of the mixed moments. Run from the repository root.
// Reuse the straight-width Node replay. No Python or transfer solver is run here.
'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const {S, N, C, B, en, ed, ceil, exp, decode, shift, s} = require('./check_paired.cjs');
const left = 58170036637956956596236307591342461218706n;
const right = 58170036637956956596236307591342461230846n;
const unit = S/(10n**41n);
const lower = [
    22694274503847052260n, -1249577873896716707491423n, 9916783233419781315792835882n,
    -21940030475453915657292251884138n, 2690945489167085991763196497656817n,
    -20352081598756877018160443559828692n, 10n**35n, -686886964166951114591549n,
    8189926015489798274593417758n, 844852072686900003495657693n,
    -19365600094157481585922539637165n, -1917762077757929534916135313195n,
    -116512260649989929143200353702n,
];
const upper = [
    87848927894676591144n, -124565479506290897690287n, 1155068532818888690649622876n,
    -11712772825776094427810032294808n, 1589587567256207967104676777848846n,
    -15499733277541141343883841168662080n, 10n**35n, -91711732898943284665267n,
    3981056359198738522430749637n, 2382852913343730983885747591n,
    -11825222359698677005367784427256n, -938457840274750999457069623515n,
    -40779446881222332842513147462n,
];

// A and U bound a two-column root, with common denominator b*d.
// The complement is controlled by the empty-mask mass in the slice transfer.
function skew(record) {
    const row = record.trim().split(/\s+/);
    assert(row.length === 31 && row.every(v => /^\d+$/.test(v)));
    const [j,k,bits,a,b,c,d,...digits] = row.map(BigInt);
    assert(0n < k && k < j && j <= 11n && a*b*c*d > 0n);
    const expected = (14n*j+2n)/3n-18n;
    assert.equal(bits, expected > 0n ? expected : 0n);
    const A = (a*d) << bits, U = (b*c) << bits, D = b*d;
    const t = (U-A) << (2n*j+1n);
    assert(0n <= t && t < A);
    const y = decode(digits.slice(0, 8));
    const x = decode(digits.slice(8, 16))+(decode(digits.slice(16)) << 54n);
    assert(y > 0n && A*y <= x*D && x*D <= U*y);
    const r = (U-A)*t, q = D*(A-t);
    assert(x*q > r*y);
    const lo = S*(x*q-r*y)/(y*q);
    const hi = ceil(S*(x*q+r*y), y*q);
    // exp(2*j*c) is needed, squared before the (N/2)-th power.
    const [e,f] = exp(2n*j*C, S);
    const dn = 4n*j*N*en;
    assert(dn < ed && N%2n === 0n && lo > 0n && hi >= lo);
    const interval = [
        S*(S*lo)**(N/2n)*(ed-dn)/(ed*f**N),
        ceil(S*(S*hi)**(N/2n)*(ed+dn), ed*e**N)
    ];
    return [Number(j), Number(k), interval];
}
const traces = s.map(t => [t]);
const rows = fs.readFileSync('problems/honeycomb/skew-ratios.txt', 'utf8').trim().split(/\r?\n/);
assert.equal(rows.length, 36);
for (const line of rows) {
    const [j,k,interval] = skew(line);
    assert.equal(traces[j][k], undefined);
    traces[j][k] = interval;
}

// Expand 2Q as a Laurent polynomial in z=exp(i theta), then square it.
// Opposite powers of z give the same trace. Combine before interval evaluation.
function test(q, low) {
    assert.equal(q.length, 13);
    const terms = q.slice(0,7).map((v,j) => [j,0,2n*v]);
    let cursor = 7;
    for (let a = 1; a <= 3; a++) {
        for (let k = 1; k <= a; k++) {
            const v = q[cursor++];
            terms.push([a,k,v], [a,-k,v]);
        }
    }
    const lead = Array(7).fill(0n);
    for (const [a,,v] of terms) lead[a] += v;
    assert(shift(lead, S).every(x => x > 0n));
    const poly = Array.from({length: 15}, () => Array(7).fill(0n));
    for (const [a,k,v] of terms) {
        for (const [b,l,w] of terms) {
            poly[a+b+2][Math.abs(k+l)] += v*w*S;
            if (low) poly[a+b+1][Math.abs(k+l)] -= B*v*w;
        }
    }
    let sum = 0n;
    for (let a = 1; a < 15; a++) {
        for (let k = 0; k <= 6; k++) {
            const v = poly[a][k];
            if (v !== 0n) sum += v*traces[a][k][(v < 0n) === low ? 1 : 0];
        }
    }
    return endpoint => {
        const z = 2n*N*((endpoint*unit-C)*ed+(low ? 1n : -1n)*en*S);
        const x = exp(z, S*ed)[low ? 1 : 0];
        assert(x > S);
        const at = shift(lead, x)[0]**2n*x*(low ? x-B : x);
        return low ? sum*S**12n-at : at-sum*S**12n;
    };
}

const min = test(lower, true), max = test(upper, false);
assert(right-left === 12140n && min(left) > 0n && max(right) > 0n);
assert(min(left+1n) <= 0n && max(right-1n) <= 0n);
console.log('36 skew records and both Laurent polynomial tests passed.');
console.log('Entropy interval [0.'+left+', 0.'+right+']');
console.log('Width '+(right-left)+' x 10^-41. Both inward steps fail.');
