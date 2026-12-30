# Primes in an Apéry set and the regularity of a monomial curve

**Raditya Muhyidin Wijaya** · Independent Researcher · [ORCID 0009-0000-7625-6596](https://orcid.org/0009-0000-7625-6596)  
30 December 2026 · Preprint & Lean 4.33.1 Verification Release (v1.0)

For coprime $3\le a<b$, put $d=ab-a-b$ and $S=\langle a,b,d\rangle$. The Apéry set at $d$ has a simple description. Take the weights $ai+bj$ with $0\le i\le b-2$ and $0\le j\le a-2$, then delete the corner of weight $2d$. Each remaining weight first occurs in degree $i+j$ and survives modulo the two endpoint parameters in exactly that degree. The last such degree is $a+b-5$. The homogeneous coordinate ring of the monomial curve with exponents $0,a,b,d$ is Cohen–Macaulay and has this regularity.

The paper answers the revised [MathOverflow question 514938 by Tien Doan](https://mathoverflow.net/questions/514938/there-always-exists-a-prime-number-p-in-mathrmap-a). The strict order $b<d$ excludes $a=2$. [Dai, Ding and Wang, Theorem 1](https://arxiv.org/pdf/2411.09446#page=2) already give a prime of $\langle a,b\rangle$ below $d$, which immediately belongs to the Apéry set. Our elementary argument allows primes on both sides of $d$ and avoids the prime number theorem, complex analysis and the Riemann hypothesis. For $a\ge31$ and $d>10^5$ the argument yields an Apéry prime in $(6d/7,8d/7]$. No priority claim is made.

## Reading guide

- [Paper](paper/manuscript.pdf) · [Standalone TeX](paper/manuscript.tex) · [Build log](paper/manuscript.log). Sections 1–2 describe the rectangle and the coordinate ring. Section 3 treats the finite cases. Sections 4–5 develop the factorial and character estimates. Sections 6–8 bound the excluded progressions. Section 9 and Tables 3–8 match the argument to the formal proof.
- [Literature comparison](STAGE_B_LITERATURE_BASELINE.md) records the question history, prior results and limits of the formal statement.
- [Lean source](lean/FrobeniusSemigroupAperyPrime.lean) · [Verification excerpt](lean/lean_audit.log) · [License](lean/LICENSE) · [Attribution](lean/NOTICE). The license and attribution cover the preserved Lean supplement.
- [Arithmetic and document checks](code/verify.py) · [Archive rebuilds](code/rebuild.py) · [Verification record](code/verification_log.txt).
- [Compressed tar source](arxiv/frobenius-semigroup-apery-prime-arxiv.tar.gz) · [ZIP source](arxiv/frobenius-semigroup-apery-prime-arxiv.zip). Each arXiv-ready archive contains only `manuscript.tex` at the root. The bibliography is inline.
- [SHA-256 manifest](SHA256SUMS) covers every other file in this directory. Preserve the original bytes and line endings when copying.

## Reproduce the PDF

Use Tectonic 0.17.0 with matching TeX resources. From the package root in PowerShell run

```powershell
Set-Location paper
$env:SOURCE_DATE_EPOCH = '1798588800'
tectonic --keep-logs -Z deterministic-mode manuscript.tex
```

The epoch gives 30 December 2026 at 00:00 UTC. The original build and two independent archive extractions produced identical 21-page PDFs. Changes to the TeX bundle, engine or fonts can affect the digest.

```text
PDF SHA-256  960bc5874dbcf35c29a36f86d3835704d627c5de61c87e007758ccb44a3835b1
```

## Replay the independent checks

Run from the package root with Python 3.10 or newer, with assertions enabled. Both scripts use the standard library.

```text
python -B code/verify.py
python -B code/rebuild.py
```

The first command runs offline. It verifies the source digest, all 280 named declarations and seven anonymous instances with starting lines, the verification excerpt, TeX references, bibliography, build log and archive contents. It checks the 905 primality records and 1,483 pairs from the original arrays, the period-30 and period-72 identities, the character calculations, the numerical bounds in Tables 1–2 and the shifted sieve on sample progressions. A minimum-length computation through $3d$ independently tests 1,525 coprime pairs with $3\le a\le47$ and $a<b\le80$. These finite examples illustrate the general proofs.

The second command requires Tectonic on the search path or the executable path as the sole argument. It extracts the source from each archive to a separate empty directory, sets the epoch, uses an empty fontconfig configuration for the bundled fonts, checks the build log and compares the resulting PDF byte for byte with the included copy.

## Scope of formal verification

`OMA.solution` at line 4725 proves the three conjuncts of the imported target. Under $2\le a<b<d$ and coprimality, failure of cancellation is equivalent to $a=2$, the greatest degree with a surviving weight is $a+b-5$, and some prime in $S$ has no predecessor obtained by subtracting $d$ in $S$. The ordering makes cancellation unconditional here. The paper derives the minimum-length identity, the full basis, the coordinate ring interpretation and the localized interval in Theorem 1.2. These deductions are outside the final Lean statement.

The accepted proof is an exact copy of the verified source, with 4,732 lines and 210,102 bytes in UTF-8 with LF endings.

```text
Lean SHA-256  26bdcb4830a6b590185ed672d439d29150519d1156499a5e54dfe74f75b56ba5
```

The three-line audit excerpt preserves the recorded Lean 4.33.1 toolchain pin, the axiom report for `OMA.solution` and the verdict field. The proof-specific record contains no compiler banner. The listed axioms are exactly `[propext, Classical.choice, Quot.sound]`. Packaging checked the preserved source and saved verification record without rerunning Lean.

### Rechecking in Lean

The proof imports `OMAStatements.S_mo_514938` and `Mathlib`. A fresh run requires the external statement module and matching Mathlib environment. The verification record gives the Mathlib revision and the digest of the LF-normalized statement. The statement module supplies the target with a placeholder body. The solution uses only the type of `OMA.S_mo_514938.main`.

In an initialized Lean 4.33.1 Lake project with both imports built, place the preserved source in the project root and run

```text
lake env lean -o FrobeniusSemigroupAperyPrime.olean FrobeniusSemigroupAperyPrime.lean
```

For a type and axiom check, place the following in `Check.lean` beside the object file.

```lean
import FrobeniusSemigroupAperyPrime
example : type_of% @OMA.S_mo_514938.main := OMA.solution
#print axioms OMA.solution
```

Run `lake env lean Check.lean` with the project root also on `LEAN_PATH`.

## Disclosure of AI assistance

OpenAI Codex and Google Antigravity assisted with mathematical development, formalization, literature searches, computational checks and manuscript preparation. The human author, Raditya Muhyidin Wijaya, takes full responsibility for the mathematics, code, references and conclusions.
