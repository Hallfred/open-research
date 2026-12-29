// Standalone integer check of the three saved honeycomb transfer files.
// Run with Node.js, optionally giving the directory of the three files.
// Uses a different grid, direct exponential series, Newton integer roots,
// and ordinary polynomials in y = 2 cos(phi). No transfer producer is run.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const dir = process.argv[2] || path.resolve(__dirname, '..');

const S = 10n**67n;
const N = 156n;
const C = 5817n*S/10000n;
const B = 463n*S/25000n;
const UNIT = S/10n**48n;
const LEFT = 581700366379569565962363075913424612274258452542n;
const RIGHT = 581700366379569565962363075913424612274258488527n;
const TRIAL = 58170036637956956596236307591342446927n*(S/10n**38n);
const GAP = [-8215866188534625231n, 14952123654898134999509n,
    -5509184705980413040555383n, 775087335165767333637442626n,
    -46488131685915208499460152147n, 10n**30n];
// The two lists are the trial coefficients, in the basis order of angular.md.
const LOW = [
    845506093118320979180n, 58690416093266494902104473n,
    -33631509162341003211060312288027n, -124208339127164405670314887309681613n,
    37135350931805753843943208405651326237n, -2249714135707522084699071368462192664645n,
    10000000000000000000000000000000000000000n, 623698049675131790067n,
    -1111495781603746227257n, -1681090966977128828574n,
    -1807955208750739457216764n, -509470070337696315310013n,
    1140410575229495856691266n, -221737632760912663211295n,
    381319000289483787644711008n, 676727685167229119588121211n,
    991808433789778508644330744n, 371253494955848869469106389n,
    187814550284464141441015820518n, -191786886804097662115152952381n,
    -455648373026876612541297407194n, -210314722221934758238211211328n,
    -11157700518208915064445829860n, -12601991592657337793352011155273n,
    66855363178274525451793280787546n, 43958582740316139661347242089171n,
    4518441025741835453895223250673n, 98782946219209062695720635384n,
    4924857872173803772623158239733116n, -3188983805402427117153666375504448n,
    -3782293109288694156434475671295168n, -566726908745888616497124402864827n,
    -42534437167224271460569762228996n, 92499599530455416882666046172n,
    1383199001828613692470119586619918n, 114502457559340519493579233552248335n,
    21645439157129009231025583871831897n, 2595446007802460989083536600775876n,
    202869034792527910389790157696599n, 21722274078905655514401613921085n,
    1869149839332969517100890780008n,
];
const HIGH = [
    1171377313919589959812n, -3677910890370117808866662386n,
    -116554313124031086360258439285628n, -204654296098552367114394866452793573n,
    43503104404885367974425519152057330604n, -2319486210712586502160092530912095721411n,
    10000000000000000000000000000000000000000n, -15046281566753974146206n,
    -21934628143562683552428n, -6515344128972539772674n,
    11190512720265695333362536n, 15723485057294409377447701n,
    12194015757912949090646182n, 1234679876387889090254823n,
    -5642233705362006729783363210n, -2542565621644547864251466849n,
    97766603582041799354366246n, 60689075457733882700463071n,
    1673970771305812180696759106169n, 463554008610848131561556402066n,
    -393570220924569804083572783292n, -139146010254989906890162701258n,
    22080953656162772939232621480n, -112739110063174396857270238156040n,
    60123446962005748593926835873709n, 43837406113471669031806079791512n,
    -329026925814841153322976229421n, -1034104760322211588967261267628n,
    11923857238458391711597617147833284n, -1805000428561613519143796159657758n,
    -4019748058616358407503024534348926n, -434665062423605705382747534440683n,
    44127903695070632580887711988117n, 11896413459060135047047982824774n,
    -62833800465315486230422604836279944n, 116249843955750275592089748638997544n,
    21281856837391305385869699204065969n, 1724610895978562034795110183622944n,
    35937488653709401667050791571129n, 39431760047206381163461927168688n,
    2092017009583715384936140322883n,
];

function up(n, d) {
    assert(n >= 0n && d > 0n);
    return (n+d-1n)/d;
}

// At 0 <= z <= 17, the first ratio after degree 140 is at most 17/141.
// Sum the rational Taylor polynomial directly without squaring.
function exponential(x, den = S) {
    assert(den > 0n && x >= 0n && x <= 17n*den);
    let power = 1n, sum = 1n, d = 1n;
    for (let i = 1n; i <= 140n; ++i) {
        power *= x;
        d *= den*i;
        sum = sum*den*i + power;
    }
    return [sum*S/d, up((124n*sum + 17n*power)*S, 124n*d)];
}

function integerRoot(x, k) {
    assert(x > 0n && k >= 1n);
    let y = 1n << up(BigInt(x.toString(2).length), k);
    for (;;) {
        const z = ((k-1n)*y + x/y**(k-1n))/k;
        if (z >= y) break;
        y = z;
    }
    assert(y**k <= x && (y+1n)**k > x);
    return y;
}

function read(name, expected, columns) {
    const rows = fs.readFileSync(path.join(dir, name+'-ratios.txt'), 'utf8')
        .trim().split(/\r?\n/);
    assert.equal(rows.length, expected);
    return rows.map(line => {
        const fields = line.trim().split(/\s+/);
        assert.equal(fields.length, columns);
        assert(fields.every(x => /^\d+$/.test(x)));
        return fields.map(BigInt);
    });
}

function dot(digits, start, bits) {
    let out = 0n;
    for (let i = start; i < start+8; ++i) {
        const digit = digits[i];
        assert(digit >= 0n && digit < (1n << (32n+bits)));
        out = (out << 32n) + digit;
    }
    return out;
}

// With common denominator d, lo/d <= rho <= hi/d.
// q=a/b is the contraction parameter used in the paired error.
function rayleigh(lo, hi, d, a, b, digits, split, bits) {
    assert(0n < lo && lo <= hi && d > 0n && a >= 0n && a < b);
    const v = dot(digits, 0, bits);
    const u = dot(digits, 8, bits) + (dot(digits, 16, bits) << split);
    assert(v > 0n && lo*v <= u*d && u*d <= hi*v);
    const radius = (hi-lo)*a*v;
    const factor = d*(b-a);
    assert(u*factor > radius);
    return [S*(u*factor-radius)/(v*factor), up(S*(u*factor+radius), v*factor)];
}

const raw = new Map();
const used = new Set();
const key = (h, d) => h+','+d;
function insert(h, d, root, step) {
    assert(!raw.has(key(h,d)));
    const [e,f] = exponential(h*C);
    const [a,b] = root;
    // a/S and b/S enclose exp(step*p), with step one or two.
    const mult = S**(step-1n), m = N/step;
    const x = S*(a*mult)**m/f**N;
    const y = up(S*(b*mult)**m, e**N);
    assert(0n < x && x <= y);
    raw.set(key(h,d), [x,y]);
}

function gcd(x,y) {
    while (y) [x,y] = [y,x%y];
    return x;
}
for (const row of read('paired', 13, 34)) {
    const [h,count,i,m,j,n,a,b,c,d,...digits] = row;
    assert(h >= 4n && h <= 28n && h%2n === 0n);
    const r = h/2n;
    let fixed = 0n;
    for (let k = 0n; k < r; ++k) fixed += 1n << gcd(k,r);
    assert(r*count === fixed && i <= r && j <= r && a*d <= b*c);
    const L = (a*d*m*n) << (i+j);
    const U = (b*c*(m+1n)*(n+1n)) << (i+j);
    const q = (U-L) << (h+1n);
    insert(h, 0n, rayleigh(L, U, b*d*m*n, q, L, digits, 57n, h), 1n);
}

assert(44n*3n**22n < 4n**22n);
for (const [name, rows, scale] of [['skew',36,2n], ['angular',77,1n]]) {
    for (const record of read(name, rows, 31)) {
        const [height,offset,s,a,b,c,d,...digits] = record;
        const h = height*scale, k = offset*scale;
        assert(0n < k && k <= h && h <= 22n && (h-k)%2n === 0n);
        const shift = (7n*h+2n)/3n - 18n;
        assert.equal(s, shift > 0n ? shift : 0n);
        const L = (a*d) << s, U = (b*c) << s;
        const qd = L**12n, qn = 4n*(U**12n-qd);
        insert(h, k, rayleigh(L, U, b*d, qn, qd, digits, 54n, h), 2n);
    }
}
assert.equal(raw.size, 126);

// The ladder's antisymmetric eigenvalue is -1. On the symmetric space
// the characteristic polynomial is x^3 - 3x^2 - x + 1. Its power sums
// satisfy this recurrence, including p0=3, p1=3, p2=11.
function ladder() {
    let a = 3n, b = 3n, c = 11n;
    for (let i = 3n; i <= N; ++i) [a,b,c] = [b,c,3n*c+b-a];
    const [e,f] = exponential(2n*C);
    const x = (c+1n)*S**(N+1n);
    return [x/f**N, up(x, e**N)];
}

const moments = new Map([[key(2,0), ladder()]]);
function trace(h0, d0) {
    const name = key(h0,d0);
    if (moments.has(name)) return moments.get(name);
    const h = BigInt(h0), d = BigInt(d0);
    assert(h >= 2n && d >= 0n && (h+d)%2n === 0n);
    let g = h, k = d, length = N;
    if (d > h) {
        g = (h+d)/2n;
        k = (d-3n*h)/2n;
        if (k < 0n) k = -k;
        length = 2n*up(h*N, h+d);
    }
    const index = key(g,k);
    assert(raw.has(index), 'missing cylinder '+index);
    used.add(index);
    let [a,b] = raw.get(index);
    if (g !== h) {
        const mult = S**(g-h);
        a = integerRoot(mult*a**h, g);
        b = integerRoot(mult*b**h, g)+1n;
    }
    const numerator = 8n*h*N;
    const den = length << length;
    assert(numerator < den && a > 0n && b >= a);
    const pair = [a*(den-numerator)/den, up(b*(den+numerator), den)];
    moments.set(name, pair);
    return pair;
}

function times(a,b) {
    const p = Array(a.length+b.length-1).fill(0n);
    a.forEach((u,i) => b.forEach((v,j) => { p[i+j] += u*v; }));
    return p;
}
function add(target, term, multiplier) {
    while (target.length < term.length) target.push(0n);
    term.forEach((x,i) => { target[i] += multiplier*x; });
}

// Ordinary polynomial shift to x/S, with common multiplier S^degree.
function shift(q, x) {
    let z = [q.at(-1)];
    for (let i = q.length-2; i >= 0; --i) {
        z = times(z,[x,S]);
        z[0] += q[i]*S**BigInt(q.length-1-i);
    }
    return z;
}

// First separate the largest squared modulus and then verify the sharper gap.
const l = trace(28,0)[0], m = trace(26,0)[1];
const rest = trace(28,0)[1]*m**14n - S*l**14n;
assert(l > m && 0n <= rest && 25n**14n*rest < S*m**14n);
const G = exponential(2n*N*(TRIAL-C))[0];
assert(B > 0n && 25n*B < S && G*25n > 2n*S);
const gapShift = shift(GAP,B);
assert(gapShift.every(x => x > 0n));
const gapPoly = times([0n,G,-S],GAP);
let gapSum = 0n;
times(gapPoly,gapPoly).forEach((v,i) => {
    if (v) gapSum += v*trace(2*i,0)[v > 0n ? 1 : 0];
});
assert(0n < gapSum && gapSum*S**11n < (B*(G-B)*gapShift[0])**2n);

// D_k(y) = 2 cos(k phi) for y = 2 cos(phi). Expand 2Q first in ordinary
// powers of y by the recursion, square by polynomial convolution, then
// convert y^m back to frequencies with binomial weights, including signs.
const D = [[2n],[0n,1n]];
for (let k = 2; k <= 14; ++k) {
    const next = [0n,...D[k-1]];
    add(next,D[k-2],-1n);
    D.push(next);
}

function checkPolynomial(q, lower) {
    const table = Array.from({length:13}, () => []);
    let index = 0;
    for (let a = 0; a <= 12; a += 2) add(table[a],D[0],q[index++]);
    for (let a = 0; a <= 6; ++a) {
        const limit = a===6 ? 14 : a+6;
        for (let k = 2-a%2; k <= limit; k += 2) add(table[a],D[k],q[index++]);
    }
    assert.equal(index, q.length);
    const lead = table.map(row => row.reduceRight((u,v) => 2n*u+v,0n));
    assert(shift(lead,S).every(v => v > 0n));
    const product = Array.from({length:29}, () => []);
    for (let i = 0; i <= 12; ++i) {
        if (!table[i].length) continue;
        for (let j = i; j <= 12; ++j) {
            if (!table[j].length) continue;
            const part = times(table[i], table[j]);
            const mult = i===j ? 1n : 2n;
            add(product[i+j+4],part,mult*S);
            if (lower) add(product[i+j+2],part,-mult*B);
        }
    }
    let total = 0n;
    product.forEach((row,h) => {
        const byD = Array(row.length).fill(0n);
        row.forEach((v,m) => {
            let binomial = 1n;
            for (let k = 0; k <= m; ++k) {
                byD[Math.abs(m-2*k)] += v*binomial;
                binomial = binomial*BigInt(m-k)/BigInt(k+1);
            }
        });
        byD.forEach((v,d) => {
            if (v) total += v*trace(h,d)[(v<0n)===lower ? 1 : 0];
        });
    });
    // total has scale 4*S^2. At angle zero the trial value below has
    // scale 4*S^28, including the two factors of the degree-12 leading test.
    return h => {
        const den = N << N;
        const z = N*((h*UNIT-C)*den + (lower ? 4n : -4n)*S);
        const t = exponential(z,S*den)[lower ? 1 : 0];
        assert(t > S);
        const value = t*t*(lower ? t*t-B*S : t*t)*shift(lead,t)[0]**2n;
        return lower ? total*S**26n-value : value-total*S**26n;
    };
}

const lower = checkPolynomial(LOW, true), upper = checkPolynomial(HIGH, false);
assert.equal(moments.size,208);
assert.equal(used.size,raw.size);
assert.equal(RIGHT-LEFT,35985n);
assert(lower(LEFT)>0n && upper(RIGHT)>0n);
assert(lower(LEFT+1n)<=0n && upper(RIGHT-1n)<=0n);
console.log('126 records, 208 moments, spectral support and both angular tests passed.');
console.log('Entropy interval [0.'+LEFT+', 0.'+RIGHT+']');
console.log('Width '+(RIGHT-LEFT)+' x 10^-48. Both inward steps fail.');
