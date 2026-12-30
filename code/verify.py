#!/usr/bin/env python3
"""Offline arithmetic and document checks. Run with python -B code/verify.py."""
from ast import literal_eval
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import re
import tarfile
import zipfile

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean/FrobeniusSemigroupAperyPrime.lean"
TEX = ROOT / "paper/manuscript.tex"
STEM = ROOT / "arxiv/frobenius-semigroup-apery-prime-arxiv"
DIGEST = "26bdcb4830a6b590185ed672d439d29150519d1156499a5e54dfe74f75b56ba5"
source = LEAN.read_bytes()
lean = source.decode("utf-8")
tex = TEX.read_bytes().decode("ascii")


def concordance():
    """Read declarations in source order, tracking namespace and section scopes."""
    assert sha256(source).hexdigest() == DIGEST
    assert len(source) == 210102 and b"\r" not in source and source.endswith(b"\n")
    lines = lean.splitlines()
    assert len(lines) == 4732
    assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b", lean)
    assert DIGEST[:32] + "\\\\\n" + DIGEST[32:] in tex
    assert (ROOT / "lean/lean_audit.log").read_text("ascii").splitlines() == [
        "leanprover/lean4:v4.33.1",
        "'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]",
        '"verdict": "accepted"',
    ]
    print("Lean 4.33.1 | 4732 lines | 210102 bytes | UTF-8 LF | recorded verdict accepted")
    print("Lean SHA-256", DIGEST)
    scopes, expected, unnamed = [], {}, set()
    # Block comments in this file contain no nesting. Keep physical lines intact.
    stripped = re.sub(r"/-.*?-/", lambda m: "\n"*m[0].count("\n"), lean, flags=re.S)
    for i, line in enumerate(stripped.splitlines(), 1):
        if line.startswith("namespace "):
            scopes.append(line.split()[1])
        elif re.match(r"^(?:noncomputable )?section\b", line):
            scopes.append("")
        elif re.match(r"^end\b", line):
            scopes.pop()
        elif re.match(r"^(?:private )?instance \(", line):
            unnamed.add(i)
        else:
            found = re.match(r"^(?:(?:private|noncomputable) )*"
                             r"(?:def|theorem|lemma|abbrev|structure) (\S+)", line)
            if found:
                name = ".".join([x for x in scopes if x] + [found[1]])
                expected[i] = name.removeprefix("MO514938.")
    assert not scopes and len(expected) == len(set(expected.values())) == 280
    assert expected[4725] == "OMA.solution" and len(unnamed) == 7
    maps = tex.split(r"\label{tab:map1}", 1)[1].split(r"\subsection*{Disclosure", 1)[0]
    hits = re.findall(r"\\cl\{([^{}]+)\}\s*&\s*(\d+)", maps)
    got = {int(i): name.replace(r"\_", "_") for name, i in hits}
    assert len(hits) == len(got) and got == expected, (
        set(got.items()) ^ set(expected.items()))
    inst = re.findall(r"\\emph\{anonymous instance\}\s*&\s*(\d+)", maps)
    assert len(inst) == 7 and set(map(int, inst)) == unnamed
    assert len(re.findall(r"&\s*\d+\s*(?=&|\\\\)", maps)) == 287
    print("Concordance | 280 named declarations and 7 anonymous instances | all lines matched")


def primality_and_coverage():
    """Read the arrays directly. No guessed witnesses or primality library."""
    def data(name):
        body = lean.split("def " + name + " :", 1)[1].split(":=", 1)[1]
        return literal_eval(body.strip().lstrip("#").split("\n]", 1)[0] + "\n]")

    primes = []
    for i, (p, base, ids) in enumerate(data("proofRows")):
        assert p >= 2 and all(0 <= j < i for j in ids)
        if i == 0:
            assert (p, base, ids) == (2, 1, [])
        else:
            factors = [primes[j] for j in ids]
            assert p > primes[-1] and prod(factors) == p-1 < 2**96
            assert pow(base, p-1, p) == 1
            assert all(pow(base, (p-1)//q, p) != 1 for q in factors)
        primes.append(p)
    assert len(primes) == 905

    covered, used, totals = set(), set(), [0]*4
    for a, ids in data("covers"):
        assert a not in covered and len(ids) % 2 == 0
        covered.add(a)
        group = 0 if a < 8 else 1 if a in (8, 10, 12) else 2 if a <= 30 else 3
        cap = (100000, 2**90, 2**38, 100000)[group]
        b = a + 1
        for i, j in zip(ids[::2], ids[1::2]):
            assert 0 <= i < len(primes) and 0 <= j < len(primes)
            p, q = primes[i], primes[j]
            assert a < p <= q < a*(b-1) and (p+q) % a == 0 and a*b <= 2*p
            used.update([p, q])
            totals[group] += 1
            b = (2*p)//a + 1
        assert (a-1)*b-a > cap
    composite = {a for a in range(3, 318) if any(a % i == 0 for i in range(2, isqrt(a)+1))}
    assert composite == covered and len(covered) == 250
    assert totals == [28, 294, 488, 673] and len(used) == 608
    assert max(used) == 898095812485029534949178797 and str(max(used)) in tex
    print("Lucas records", len(primes), "| composite moduli", len(covered),
          "| prime pairs", sum(totals), totals, "| distinct witnesses", len(used))
    print("Largest witness", max(used))


def factorials():
    def check(period, signed):
        assert sum(Q(1, k) for k in signed) == 0
        assert lcm(*map(abs, signed)) == period

        def coeff(t):
            return sum((1 if k > 0 else -1)*(t//abs(k)) for k in signed)

        hits = set()
        for i in range(period):
            assert coeff(i) == coeff(i+period) and coeff(i) in (0, 1)
            if coeff(i):
                hits.add(i)
        return hits

    a = check(30, (1, -2, -3, -5, 30))
    assert set(range(1, 6)) <= a
    signed = (3, -4, -6, 8, -9, 12, 18, -24, -36)
    b = check(72, signed)
    runs = [(3, 3), (15, 19), (21, 27), (33, 35), (39, 43),
            (51, 51), (57, 67), (69, 71)]
    assert b == {i for s, t in runs for i in range(s, t+1)}
    assert {i for i in b if i < 15} == {3}
    coeffs = []
    for p in (2, 3):
        total = 0
        for k in signed:
            n = abs(k)
            while n % p == 0:
                total -= Q(12, k)
                n //= p
        coeffs.append(total)
    assert coeffs == [3, Q(-1, 2)]
    # log 2 = 2 atanh(1/3), with a geometric majorant on the remainder.
    lo = sum(Q(2, (2*i+1)*3**(2*i+1)) for i in range(10))
    hi = lo + Q(2, 21*3**21)*Q(9, 8)
    assert Q(".693147180") < lo < hi < Q(".6932")
    assert 2**19 <= 3**12 and 3**41 <= 2**65 and 2**65 <= 5**28 and 5**3 <= 2**7
    assert (Q(7, 15) + Q(3, 10)*Q(19, 12) + Q(65, 168))*Q(".6931") >= Q(".92")
    assert (Q(7, 15) + Q(3, 10)*Q(65, 41) + Q(7, 18))*Q(".6932") <= Q(".924")
    assert 3**94 <= 2**149 and (3-Q(149, 188))*lo > Q("1.530")
    assert Q("1.530")-Q("1.11")*Q(4, 5) == Q(".642")
    assert Q("1.07")**2 > Q(8, 7) and Q(8, 7)**5 < 2
    assert 2**83 <= 100000**5 and 83*lo > Q("11.5")*5
    assert 90*lo > 60 and 38*lo > 26
    assert Q(761, 280)-Q(130, 41)*hi > Q(".5")
    assert 316**2 < 100000 <= 2**17 and 17*hi < 12
    assert Q("1.11")+Q(245, 316) < 2
    assert Q(".92") - Q("1.11")*Q(3, 4) > Q(16*169, 100000) + Q(12, 316)
    for q in [3, 4]:
        def chi(t):
            return int(t % q == 1) - int(t % q == q-1)
        for i in range(2*q):
            assert all(chi(i*j) == chi(i)*chi(j) for j in range(q))
            assert sum(map(chi, range(1, i+1))) == int(1 <= i % q < q-1)
    print("Periods 30 and 72 | binary coefficients | 36 hits modulo 72 | main term 3 log 2 - (log 3)/2")
    print("Chebyshev constants, prime powers, characters modulo 3 and 4 | passed")


def tabulated(key):
    part = tex.split(r"\label{tab:" + key + "}", 1)[1]
    part = part.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0]
    return [line.removesuffix(r"\\").replace("$", "").split(" & ")
            for line in part.strip().splitlines()]


def scalar_comparison():
    """Test the printed numbers, including all outward roundings, as rationals."""
    def upper(v, b, k, j):
        assert v**k <= 2**j and Q(".6932")*j <= k*b

    def low(l, w):
        return Q(".642") - Q(7, 2)*(6*(1+l)**2/w**2 + Q("6.42")/w)

    rows = tabulated("large")
    assert [r[0] for r in rows] == [
        "8,10,12", "Other 8--30", "31--49", "50--999", "1000--4999", r"\ge5000"]
    btests = [(84, 5, 32), (210, 4, 31), (343, 2, 17), (7000, 5, 64),
              (35000, 7, 106), (Q("7.1"), 6, 17)]
    ntests = [(5, 48), (7, 52), (3, 16), (3, 16), (21, 136), (7, 37)]
    assert low(Q(17), Q(4000)) > Q(".62")
    caps = []
    for i, row in enumerate(rows):
        R, M, l, alpha, beta, B, n, last = map(Q, row[1:])
        caps.append((R, M))
        assert beta == (Q(1, 2) if i == 5 else 1)
        assert [60, 26, 17, 20, 24, 26][i] == l
        v, k, j = btests[i]
        upper(v, B, k, j)
        t = beta*l-B
        upper(n, (1-2*alpha)*t, *ntests[i])
        assert 0 < alpha < Q(".5") and alpha*t >= Q("2.1")
        assert alpha*B >= Q(".5") and (1-2*alpha)*beta*l >= 1
        U = (l+Q(".14"))*(R/(alpha*t+Q(".5"))+M/n)
        assert last-1 < 10**6*U <= last < 620000
        print("Selberg threshold", l, "| upper per million", last)
    bands = tabulated("bands")
    wtests = [(4, 33), (1, 9), (3, 32), (1, 12), (3, 43), (1, 17)]
    assert len(bands) == len(wtests) and 7*317 < Q("7.1")*316
    ends = list(map(Q, ("11.5", "12.5", 15, 17, 20, 24, 26)))
    for i, row in enumerate(bands):
        amin, l, u, w, R, first, last = map(Q, row)
        assert (l, u) == (ends[i], ends[i+1])
        assert amin == [31, 31, 31, 50, 1000, 5000][i]
        assert (R, Q(".16")) == caps[max(i, 2)]
        upper(w, l/2, *wtests[i])
        V = (u+Q(".14"))*(Q(4, 15)*R+Q(".32")*Q("7.1")/w)
        assert last-1 < 10**6*V <= last < first <= 10**6*low(l, w) < first+1
        print("Wheel band", l, "to", u, "| lower and upper per million", first, last)

    maxima = [Q(0)]*4
    for a in range(8, 500):
        i = 0 if a in (8, 10, 12) else 1 if a <= 30 else 2 if a <= 49 else 3
        phi = sum(gcd(a, k) == 1 for k in range(a))
        js = [j for j in range(1+(a-2)//7) for s in (-1, 1) if gcd(a, j+s) == 1]
        R = Q(sum(a-1-7*j for j in js), 2*(a-1)*phi)
        M = Q(len(js), 2*a)
        assert R <= caps[i][0] and M <= caps[i][1]
        maxima[i] = max(R, maxima[i])
    assert maxima == [Q(1, 4), Q(37, 204), Q(61, 492), Q(21, 200)]
    for i, a in [(3, 500), (4, 1000), (5, 5000)]:
        add = (max(Q(9*35, 16*a), Q(17, 960)) if i < 5 else
               max(Q(85, 2*a), Q(33, 11520)))
        assert Q(1, 14)+add <= caps[i][0] and caps[i][1] >= Q(".16")
    print("Weighted totals | 492 small moduli | maxima", *maxima, "| three tail thresholds")


def wheel():
    for a in range(30):
        g = gcd(a, 30)
        phi = sum(gcd(k, g) == 1 for k in range(g))
        for r in range(30):
            count = 0
            for i in range(30):
                count += gcd(r+a*i, 30) == 1
                assert 15*phi*count <= 4*g*i + 30*phi
            assert phi*count <= 8*g
    print("Wheel | 900 step/start combinations | 27000 prefix inequalities")


def shifted_sieve():
    """Test the Selberg square, including shifted endpoints and singletons."""
    def phi(n):
        return sum(gcd(n, k) == 1 for k in range(n))

    def mu(n):
        primes = [k for k in range(2, n+1) if n % k == 0 and
                  all(k % j for j in range(2, isqrt(k)+1))]
        return (-1)**len(primes) if prod(primes) == n else 0

    count = 0
    for a in (4, 9, 10, 17, 30, 49):
        for z in (1, 8, 15, 29):
            D = [n for n in range(1, z+1) if gcd(n, a) == 1 and mu(n)]
            J = sum(Q(1, phi(n)) for n in D)
            H = sum(Q(1, n) for n in range(1, z+1))
            assert H*phi(a) <= a*J
            y = {m: Q(mu(m), phi(m))/J for m in D}
            weights = {e: e*sum(mu(m//e)*y[m] for m in D if m % e == 0) for e in D}
            assert weights[1] == 1 and max(map(abs, weights.values())) <= 1
            for m in D:
                assert sum(weights[e]/e for e in D if e % m == 0) == y[m]
            assert sum(weights[e]*weights[f]/lcm(e, f) for e in D for f in D) == 1/J
            for u, v, r in [(101, 101, 101), (103, 463, 1), (300, 570, 0), (43, 73, 41)]:
                ap = [n for n in range(u, v+1) if (n-r) % a == 0]
                for m in {lcm(e, f) for e in D for f in D}:
                    assert abs(sum(n % m == 0 for n in ap)-Q(v-u, m*a)) <= 1
                square = sum(sum(weights[e] for e in D if n % e == 0)**2 for n in ap)
                primes = sum(all(n % k for k in range(2, isqrt(n)+1)) for n in ap)
                assert primes <= square <= (v-u)/(a*J) + z*z <= (v-u)/(phi(a)*H) + z*z
                count += 1
    print("Selberg square, inversion, harmonic and shifted-count controls |", count, "cases")


def examples():
    limit = 3*48*80
    prime = bytearray([1])*(limit+1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(limit)+1):
        if prime[p]:
            prime[p*p::p] = bytes(1+(limit-p*p)//p)
    pairs = 0
    for a in range(3, 48):
        for b in range(a+1, 81):
            if gcd(a, b) != 1:
                continue
            d = a*b-a-b
            assert b < d and (a-1)**2 < d
            end, inf = 3*d, 3*d+1
            # Independent minimum-length dynamic program. No rectangle in the recursion.
            dist = [inf]*(end+1)
            dist[0] = 0
            for c in (a, b, d):
                for n in range(c, end+1):
                    dist[n] = min(dist[n], dist[n-c]+1)
            assert all(dist[n+d] == dist[n]+1 for n in range(2*d+1) if dist[n] < inf)
            apery = {n for n in range(end+1) if dist[n] < inf and (n < d or dist[n-d] == inf)}
            alive = {n: dist[n] for n in range(end+1)
                     if dist[n] < inf and (n < d or dist[n-d] >= dist[n])}
            rect = {a*i+b*j: i+j for i in range(b-1) for j in range(a-1)}
            assert len(rect) == d+1 and rect.pop(2*d) == a+b-4
            assert alive == rect and set(alive) == apery and max(alive.values()) == a+b-5
            assert alive[a*(b-2)+b*(a-3)] == a+b-5
            witnesses = sorted(n for n in apery if prime[n])
            assert witnesses
            if (a, b) in {(3, 4), (4, 9), (6, 25), (8, 9)}:
                print("Example", (a, b), "| d", d, "| last degree", a+b-5,
                      "| primes", len(witnesses), "| first", witnesses[0])
            if (a, b) == (4, 9):
                assert witnesses == [13, 17, 29, 37] and alive[37] == 8 and 27 not in apery
            for p in range(6*d//7+1, 8*d//7+1):
                if prime[p] and p not in apery:
                    j = (abs(p-d)*pow(b, -1, a)) % a
                    assert b*j <= abs(p-d) and 7*j <= a-2
                    assert gcd(j+(1 if p <= d else -1), a) == 1
            pairs += 1
    assert pairs == 1525
    print("Semigroups | 1525 pairs | dynamic programs through 3d | both row orientations")


def documents():
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex))
    assert len(set(labels)) == len(labels) and refs <= set(labels)
    bib = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    cites = re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex)
    assert len(bib) == len(set(bib)) == 8 and set(bib) == set(cites)
    log = TEX.with_suffix(".log").read_text("utf-8")
    assert not re.search(r"Warning:|Overfull|Underfull|Missing character:|^! |undefined", log, re.M)
    pages = int(re.search(r"Output written on manuscript.xdv \((\d+) pages", log)[1])
    print("TeX | ASCII |", pages, "pages |", len(refs), "distinct references resolved |",
          len(bib), "bibliography entries cited | clean log")
    with tarfile.open(str(STEM)+".tar.gz", "r:gz") as archive:
        assert archive.getnames() == [TEX.name] and archive.getmembers()[0].isfile()
        assert archive.extractfile(TEX.name).read() == TEX.read_bytes()
    with zipfile.ZipFile(str(STEM)+".zip") as archive:
        assert archive.namelist() == [TEX.name] and archive.read(TEX.name) == TEX.read_bytes()
    print("Both source archives | one matching manuscript.tex at root")
    for file in (TEX, TEX.with_suffix(".pdf"), Path(str(STEM)+".tar.gz"), Path(str(STEM)+".zip")):
        print(sha256(file.read_bytes()).hexdigest(), file.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    concordance()
    primality_and_coverage()
    factorials()
    scalar_comparison()
    wheel()
    shifted_sieve()
    examples()
    documents()
    print("PASS | independent checks complete | Lean was not rerun")
