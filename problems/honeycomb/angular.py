"""Angular tests for the signed single-row spectrum of the honeycomb model."""
from fractions import Fraction as Q
from pathlib import Path

import paired as p

HERE = Path(__file__).resolve().parent
B = Q(1852, 100000)
N = 156
E = Q(4, N << N)
LIMITS = (6, 7, 8, 9, 10, 11, 14)
BASIS = ([(a, 0) for a in range(0, 13, 2)]
         + [(a, d) for a, stop in enumerate(LIMITS)
            for d in range(1 if a % 2 else 2, stop+1, 2)])
RECORDS = ([(h, h) for h in range(2, 17)]
           + [(h, d) for h in range(3, 22, 2)
              for d in range(1, {19: 14, 21: 12}.get(h, h), 2)]
           + [(16, 14)] + [(h, d) for h in (18, 20, 22) for d in (8, 10, 12, 14)])


def witness(line, index, prior=False):
    """Power the contraction proof without producing a new vector."""
    height, offset, shift, a, b, c, d, *digits = map(int, line.split())
    if prior:
        height *= 2
        offset *= 2
    if ((height, offset) != index or min(a, b, c, d) <= 0
            or shift != max(0, (7*height+2)//3-18) or len(digits) != 24):
        raise ValueError("invalid transfer record")
    lo, hi = Q(a << shift, b), Q(c << shift, d)
    den, low, high = (p.decode(digits[k:k+8]) for k in (0, 8, 16))
    if den <= 0:
        raise ValueError("nonpositive denominator")
    avg = Q(low + (high << 54), den)
    ratio = 4*((hi/lo)**12-1)
    if not lo <= avg <= hi or not 0 <= ratio < 1:
        raise ArithmeticError("invalid paired envelope")
    radius = (hi-lo)*ratio/(1-ratio)
    return p.outward(avg-radius, avg+radius)


def root_floor(x, k):
    """Greatest nonnegative integer y with y**k <= x."""
    if x < 0 or k < 1:
        raise ValueError("invalid root")
    low, high = 0, 1 << ((x.bit_length()+k-1)//k)
    while high-low > 1:
        mid = (low+high)//2
        if mid**k <= x:
            low = mid
        else:
            high = mid
    return low


def rescale(bounds, h, g):
    """Outward rational enclosure for a positive quantity to power h/g."""
    if h == g:
        return bounds
    lo, hi = bounds
    left = root_floor((lo**h*p.GRID**g)//1, g)
    right = root_floor((hi**h*p.GRID**g)//1, g)+1
    return Q(left, p.GRID), Q(right, p.GRID)


def raw_moments():
    """Scaled cylinder approximations before finite-period allowances."""
    if 2*22*Q(3, 4)**22 >= 1:
        raise ArithmeticError("cross-ratio contraction failed")
    result = {}
    paired = Path(p.__file__).with_name("paired-ratios.txt").read_text().splitlines()
    for h, line in zip(range(4, 29, 2), paired, strict=True):
        lo, hi = p.outward(*p.paired(line, h))
        a, b = p.exp_bounds(h*p.C)
        result[h, 0] = p.outward((lo/b)**N, (hi/a)**N)
    prior = [(2*j, 2*k) for k in range(1, 7)
             for j in range(k+1, 12 if k <= 3 else 9)]
    for source, keys, old in (("skew-ratios.txt", prior, True),
                               ("angular-ratios.txt", RECORDS, False)):
        lines = (HERE/source).read_text().splitlines()
        for index, line in zip(keys, lines, strict=True):
            lo, hi = witness(line, index, old)
            a, b = p.exp_bounds(index[0]*p.C)
            result[index] = p.outward((lo/b**2)**(N//2), (hi/a**2)**(N//2))
    return result


def coefficients(q, lower):
    """Use t**a cos(d phi) in a simultaneous eigenbasis."""
    terms = list(zip(BASIS, q, strict=True))
    factors = [(4, 1), (2, -B)] if lower else [(4, 1)]
    result = {}
    for (a, k), x in terms:
        for (b, l), y in terms:
            for m in (k+l, abs(k-l)):
                for r, z in factors:
                    index = (a+b+r, m)
                    result[index] = result.get(index, 0) + Q(x*y, 2)*z
    return result


def traces():
    raw = raw_moments()
    ladder = p.ladder(N)
    a, b = p.exp_bounds(2*p.C)
    result = {(2, 0): p.outward(ladder/b**N, ladder/a**N)}
    for h, d in coefficients([1]*len(BASIS), True):
        if (h, d) == (2, 0):
            continue
        if d <= h:
            g, k, length = h, d, N
        else:
            g, k = (h+d)//2, abs(d-3*h)//2
            length = 2*((h*N+h+d-1)//(h+d))
        lo, hi = rescale(raw[g, k], h, g)
        delta = 2*h*N*Q(4, length << length)
        if not 0 < delta < 1:
            raise ArithmeticError("invalid locality allowance")
        result[h, d] = p.outward(lo*(1-delta), hi*(1+delta))
    return result


def support(s):
    base = {j: s[2*j, 0] for j in range(1, 15)}
    floor = base[14][0]/base[13][1]
    coarse = Q(1, 25)
    g = p.exp_bounds(2*N*(p.H_LO-p.C))[0]
    if not (1 < floor and 0 <= base[14][1]-floor**14 < coarse**14
            and 0 < B < coarse < g/2):
        raise ArithmeticError("initial spectral separation")
    p.positive_shift(p.GAP, B)
    gap = p.trace_form(base, p.GAP, [(4, 1), (3, -2*g), (2, g*g)], True)
    if not 0 < gap < (B*(g-B)*p.value(p.GAP, B))**2:
        raise ArithmeticError("support test failed")


def leading(q):
    result = [0]*13
    for (a, _), x in zip(BASIS, q, strict=True):
        result[a] += x
    p.positive_shift(result, 1)
    return result


LOW = [
    845506093118320979180, 58690416093266494902104473,
    -33631509162341003211060312288027, -124208339127164405670314887309681613,
    37135350931805753843943208405651326237, -2249714135707522084699071368462192664645,
    10000000000000000000000000000000000000000, 623698049675131790067,
    -1111495781603746227257, -1681090966977128828574,
    -1807955208750739457216764, -509470070337696315310013,
    1140410575229495856691266, -221737632760912663211295,
    381319000289483787644711008, 676727685167229119588121211,
    991808433789778508644330744, 371253494955848869469106389,
    187814550284464141441015820518, -191786886804097662115152952381,
    -455648373026876612541297407194, -210314722221934758238211211328,
    -11157700518208915064445829860, -12601991592657337793352011155273,
    66855363178274525451793280787546, 43958582740316139661347242089171,
    4518441025741835453895223250673, 98782946219209062695720635384,
    4924857872173803772623158239733116, -3188983805402427117153666375504448,
    -3782293109288694156434475671295168, -566726908745888616497124402864827,
    -42534437167224271460569762228996, 92499599530455416882666046172,
    1383199001828613692470119586619918, 114502457559340519493579233552248335,
    21645439157129009231025583871831897, 2595446007802460989083536600775876,
    202869034792527910389790157696599, 21722274078905655514401613921085,
    1869149839332969517100890780008,
]
H_LO = Q("0.581700366379569565962363075913424612274258452542")
HIGH = [
    1171377313919589959812, -3677910890370117808866662386,
    -116554313124031086360258439285628, -204654296098552367114394866452793573,
    43503104404885367974425519152057330604, -2319486210712586502160092530912095721411,
    10000000000000000000000000000000000000000, -15046281566753974146206,
    -21934628143562683552428, -6515344128972539772674,
    11190512720265695333362536, 15723485057294409377447701,
    12194015757912949090646182, 1234679876387889090254823,
    -5642233705362006729783363210, -2542565621644547864251466849,
    97766603582041799354366246, 60689075457733882700463071,
    1673970771305812180696759106169, 463554008610848131561556402066,
    -393570220924569804083572783292, -139146010254989906890162701258,
    22080953656162772939232621480, -112739110063174396857270238156040,
    60123446962005748593926835873709, 43837406113471669031806079791512,
    -329026925814841153322976229421, -1034104760322211588967261267628,
    11923857238458391711597617147833284, -1805000428561613519143796159657758,
    -4019748058616358407503024534348926, -434665062423605705382747534440683,
    44127903695070632580887711988117, 11896413459060135047047982824774,
    -62833800465315486230422604836279944, 116249843955750275592089748638997544,
    21281856837391305385869699204065969, 1724610895978562034795110183622944,
    35937488653709401667050791571129, 39431760047206381163461927168688,
    2092017009583715384936140322883,
]
H_HI = Q("0.581700366379569565962363075913424612274258488527")


def check(s, left=H_LO, right=H_HI):
    support(s)
    if not p.H_LO < left < right < p.H_HI:
        raise ArithmeticError("invalid refinement")
    low, high = coefficients(LOW, True), coefficients(HIGH, False)
    lo = sum(c*s[key][int(c < 0)] for key, c in low.items())
    hi = sum(c*s[key][int(c > 0)] for key, c in high.items())
    x = p.exp_bounds(N*(left+E-p.C))[1]
    y = p.exp_bounds(N*(right-E-p.C))[0]
    if not 1 < x < y:
        raise ArithmeticError("invalid trial bracket")
    if lo <= x**2*(x**2-B)*p.value(leading(LOW), x)**2:
        raise ArithmeticError("lower endpoint not certified")
    if hi >= y**4*p.value(leading(HIGH), y)**2:
        raise ArithmeticError("upper endpoint not certified")
    return left, right


if __name__ == "__main__":
    left, right = check(traces())
    print("208 signed single-row moments at width", N)
    print(f"[0.{int(left*10**48):048d}, 0.{int(right*10**48):048d}]")
    print("width in units of 10^-48:", (right-left)*10**48)
