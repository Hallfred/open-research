// Independent integer replay of the stored honeycomb paired pressure records.
// Run with Node.js from the repository root, e.g.
// node problems/honeycomb/verification/check_paired.cjs
// or provide the path to paired-ratios.txt as the sole argument.
// This checks the numerical deductions. Regenerate the records separately
// with verify-paired.sh to check their provenance and the C++ products.
'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const input = process.argv[2] || 'problems/honeycomb/paired-ratios.txt';
const lines = fs.readFileSync(input, 'utf8').trim().split(/\r?\n/);
assert.equal(lines.length, 13);

// Unless otherwise indicated, quantities on the fixed-point grid are stored
// as their exact integer numerators with denominator S.
const S = 10n**56n;
const N = 128n;
const en = 4n, ed = N*(1n << N); // locality bound E = en / ed
const C = 5817n*S/10000n;
const B = 185n*S/10000n;
const G = 200018759513705151977779110051n*(S/200000000000000000000000000000n);
const left = 58170036637956956596236307591342446927n;
const right = 58170036637956956596236307591342472882n;
const unit = 10n**18n; // one 10^-38 step on the S grid

// Coefficients in ascending order, copied as input data, without running
// Python or accessing its interval arithmetic.
const GAP = [
    -8215866188534625231n, 14952123654898134999509n, -5509184705980413040555383n,
    775087335165767333637442626n, -46488131685915208499460152147n, 10n**30n
];
const LOW = [
    6692053276743837n, -53705481757917943090n, 37459423374852351006429n,
    -9243484728711855180247883n, 1025279347103412228935004731n,
    -52322317041329038296064810744n, 10n**30n
];
const HIGH = [
    56743705361737413n, -144591824878307767214n, 70911917959028280007638n,
    -13946455781787342266976113n, 1307193974456788454840766530n,
    -58383787322312529672446039670n, 10n**30n
];

function ceil(x, y) {
    assert(x >= 0n && y > 0n);
    return (x+y-1n)/y;
}

// Direct degree-110 series at x/d, with no argument reduction. The terms
// after degree 110 are bounded above by term_110 * 17/(111-17).
function exp(x, d) {
    assert(d > 0n && x >= 0n && x <= 17n*d);
    let term = 1n, total = 1n, den = 1n;
    for (let j = 1n; j <= 110n; j++) {
        term *= x;
        total = total*d*j + term;
        den *= d*j;
    }
    return [S*total/den, ceil(S*(94n*total+17n*term), 94n*den)];
}

// Direct path count for each choice of seam mask.
function ladder() {
    let trace = 0n;
    for (let start = 0; start < 4; start++) {
        let a = [0n, 0n, 0n, 0n];
        a[start] = 1n;
        for (let j = 0n; j < N; j++) {
            const b = [0n, 0n, 0n, 0n];
            for (let k = 0; k < 4; k++) {
                for (let i = 0; i < 4; i++) {
                    if (!(k&i)) b[k] += a[i]*(k+i ? 1n : 2n);
                }
            }
            a = b;
        }
        trace += a[start];
    }
    return trace;
}

function decode(ds) {
    assert.equal(ds.length, 8);
    assert(ds.every(d => d >= 0n && d < (1n << 60n)));
    return ds.reduce((z, d) => z*(1n << 32n)+d, 0n);
}

function necklaceCount(bits) {
    // Classify words directly to check the row counts independently.
    const mask = (1 << bits)-1;
    let rows = 0n;
    for (let word = 0; word <= mask; word++) {
        let least = word;
        for (let j = 1; j < bits; j++) {
            const other = ((word << j) & mask) | (word >> (bits-j));
            if (other < least) least = other;
        }
        if (least === word) rows++;
    }
    return rows;
}

function paired(line, height) {
    const fields = line.trim().split(/\s+/);
    assert.equal(fields.length, 34);
    assert(fields.every(f => /^\d+$/.test(f)));
    const [h, rows, i, m, j, n, a, b, c, d, ...digits] = fields.map(BigInt);
    assert.equal(h, height);
    assert.equal(rows, necklaceCount(Number(h/2n)));
    assert(i <= h/2n && j <= h/2n && m*n*a*b*c*d > 0n && a*d <= b*c);

    // L=ln/ld, U=un/ud, k=kn/kd.  The paired estimate has numerator
    // an and denominator ad, and the error radius is rn/rd.
    const ln = a << (i+j), ld = b;
    const un = (c << (i+j))*(m+1n)*(n+1n), ud = d*m*n;
    const t = un*ld-ln*ud;
    const kn = t << (h+1n), kd = ud*ln;
    assert(kn > 0n && kn < kd);
    const ad = decode(digits.slice(0, 8));
    const an = decode(digits.slice(8, 16))+(decode(digits.slice(16)) << 57n);
    assert(ad > 0n && an*ld >= ln*ad && an*ud <= un*ad);
    const rn = t*kn, rd = ud*ld*(kd-kn);
    assert(an*rd > ad*rn);
    const lo = S*(an*rd-ad*rn)/(ad*rd);
    const hi = ceil(S*(an*rd+ad*rn), ad*rd);
    assert(lo > 0n && lo <= hi);

    const [ea, eb] = exp(h*C, S);
    const dn = 2n*h*N*en;
    assert(dn < ed);
    return [
        S*lo**N*(ed-dn)/(ed*eb**N),
        ceil(S*hi**N*(ed+dn), ed*ea**N)
    ];
}

const s = [];
const [f, g] = exp(2n*C, S);
const t1 = ladder();
s[1] = [t1*S**(N+1n)/g**N, ceil(t1*S**(N+1n), f**N)];
for (let j = 2; j <= 14; j++) s[j] = paired(lines[j-2], BigInt(2*j));
for (let j = 1; j <= 14; j++) assert(s[j][0] > 0n && s[j][1] >= s[j][0]);

// Expand q(x)^2 times a polynomial with a common integer scale.
// The trace adds one power of S to that scale.
function form(q, a, upper) {
    let out = 0n;
    for (let i = 0; i < q.length; i++) {
        for (let j = 0; j < q.length; j++) {
            for (let k = 0; k < a.length; k++) {
                const coef = q[i]*q[j]*a[k];
                if (coef === 0n) continue;
                const endpoint = ((coef > 0n) === upper) ? 1 : 0;
                out += coef*s[i+j+k][endpoint];
            }
        }
    }
    return out;
}

// Shift via polynomial Horner evaluation. All coefficients have common
// scale S^degree. The constant coefficient is S^degree * q(x/S).
function shift(q, x) {
    let shifted = [q.at(-1)];
    for (let i = q.length-2; i >= 0; i--) {
        const next = Array(shifted.length+1).fill(0n);
        for (let j = 0; j < shifted.length; j++) {
            next[j] += shifted[j]*x;
            next[j+1] += shifted[j]*S;
        }
        next[0] += q[i]*S**BigInt(q.length-i-1);
        shifted = next;
    }
    return shifted;
}

for (const [q, origin] of [[GAP, B], [LOW, S], [HIGH, S]]) {
    assert(shift(q, origin).every(v => v > 0n));
}
const l = s[14][0], m = s[13][1];
const remainder = s[14][1]*m**14n-l**14n*S;
assert(l > m && remainder >= 0n && remainder*25n**14n < S*m**14n);
assert(0n < B && 25n*B < S && 25n*G > 2n*S);

// The trace here has scale S^3, the value at B has scale S^14.
const gapTrace = form(GAP, [0n, 0n, G*G, -2n*S*G, S*S], true);
const gapAtB = (B*(G-B)*shift(GAP, B)[0])**2n;
assert(gapTrace > 0n && gapTrace*S**11n < gapAtB);

// These traces have scale S^2, the trial evaluations scale S^14.
const low = form(LOW, [0n, -B, S], false);
const high = form(HIGH, [0n, 0n, S], true);
function margin(endpoint, lower) {
    const z = 2n*N*((endpoint*unit-C)*ed+(lower ? 1n : -1n)*en*S);
    const x = exp(z, S*ed)[lower ? 1 : 0];
    assert(x > S);
    if (lower) return low*S**12n-x*(x-B)*shift(LOW, x)[0]**2n;
    return x*x*shift(HIGH, x)[0]**2n-high*S**12n;
}
assert(left < right && margin(left, true) > 0n && margin(right, false) > 0n);
assert(margin(left+1n, true) <= 0n && margin(right-1n, false) <= 0n);
console.log('13 paired records checked, ladder and spectral tests passed.');
console.log('Entropy interval [0.'+left+', 0.'+right+']');
console.log('Width '+(right-left)+' x 10^-38. Both inward steps fail.');

// Expose the verified straight moments and integer primitives to check_skew.cjs.
module.exports = {S, N, C, B, en, ed, ceil, exp, decode, shift, s};
