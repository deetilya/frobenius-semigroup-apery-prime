# Literature comparison for MathOverflow 514938

Private research note · 30 December 2026  
Companion to [Primes in an Apéry set and the regularity of a monomial curve](paper/manuscript.pdf) by Raditya Muhyidin Wijaya

## Principal finding

The prime-existence assertion follows immediately from a theorem that predates the question. Put $T=\langle a,b\rangle$, $d=ab-a-b$ and $S=\langle a,b,d\rangle$. [Dai, Ding and Wang, Theorem 1](https://arxiv.org/pdf/2411.09446#page=2) supply a prime $p\in T$ with $p\le d$ for coprime $2<a<b$. The Frobenius formula gives $d\notin T$. Thus $p<d$, so $p\in S$ and $p-d<0$. This is exactly the required Apéry condition. The manuscript states this implication in the abstract and Section 1.

The article gives an elementary proof that allows the prime to lie on either side of $d$. In one range it specifies an interval around $d$. The contribution also includes an explicit description of the surviving monomials, a finite certificate and a formal proof of the three arithmetic targets. The sources below do not justify a claim of first discovery, first elementary proof, first formalization or optimal constants.

## The question and the change of hypotheses

The [original question page](https://mathoverflow.net/questions/514938/there-always-exists-a-prime-number-p-in-mathrmap-a) identifies **Tien Doan** as the author of *There always exists a prime number $p\in\mathrm{Ap}_{A}$*, posted 5 September 2026 at 13:53. The page displayed two comments and no posted answer at inspection on 30 December 2026. Times below follow the site display.

- On 7 September at 13:19, Arlo observed that $(a,b)=(2,3)$ gives $d=1$ and Apéry set $\{0\}$.
- On 7 September at 17:36, Doan acknowledged the example and proposed the strict order $a<b<d$.
- The [revision history](https://mathoverflow.net/posts/514938/revisions) shows Doan's change in revision 4 on 8 September at 00:31 and a typesetting edit by LSpice in revision 5 at 13:01.

The post starts with the normal form including zero. The projective parametrization therefore has exponents $0,a,b,d$ over an infinite field. The ordered triple of positive generators gives the same additive semigroup. For $a=2$ one has $d=b-2$, so the revised order rules this case out. Conversely, $a\ge3$ implies $(a-2)b-a>0$. The revised question about failure of Cohen–Macaulayness is consequently settled by proving Cohen–Macaulayness throughout the permitted range. The regularity requested is that of the homogeneous coordinate ring. The prime is an ordinary rational prime among the least nonnegative representatives in $S$ modulo $d$.

## Sources checked against the manuscript

The eight items below correspond to every entry in the inline bibliography. The links identify the text or the publisher record used for each comparison.

### Numerical semigroups and the curve

1. **Doan**. The [question](https://mathoverflow.net/questions/514938/there-always-exists-a-prime-number-p-in-mathrmap-a), comments and [revision history](https://mathoverflow.net/posts/514938/revisions) determine the hypotheses, the three assertions and the interpretation of the Apéry set. See Section 1.
2. **J. C. Rosales and P. A. García-Sánchez**, [*Numerical Semigroups*](https://link.springer.com/book/10.1007/978-1-4419-0160-6), Developments in Mathematics 20, Springer, 2009. In the [book text](https://dylan-c-beck.github.io/mini-course_Numerical_Semigroups_Garcia-Sanchez_Rosales.pdf), Lemma 2.4 gives the least-representative interpretation, and Proposition 2.13 gives the two-generator Frobenius and genus formulas. The association with Sylvester is also recorded by [Ramírez Alfonsín and Skałba, p. 1001 and reference 5](https://www.numdam.org/item/10.5802/crmath.104.pdf). The paper uses the mathematical formula and avoids assigning historical priority for the separate gap-count and largest-gap results. The 1884 source was not independently inspected.
3. **P. Gimenez and M. González-Sánchez**, [*Castelnuovo–Mumford regularity of projective monomial curves via sumsets*](https://doi.org/10.1007/s00009-023-02482-3), Mediterranean Journal of Mathematics 20 (2023), article 287. In the [journal text](https://d-nb.info/1309840075/34), Proposition 2.6 characterizes the Cohen–Macaulay case by the absence of exceptional elements. Remark 3.6(2) describes membership using sumsets, and Theorem 3.7 computes regularity from the exceptional and homogeneous Apéry sets. Use journal numbering. The inclusion of zero makes membership in $kA$ equivalent to representation of length at most $k$. Section 2 of the manuscript proves cancellation by elementary substitutions, identifies the full quotient basis and exhibits a monomial of degree $a+b-5$.

### Primes represented by two generators

4. **J. L. Ramírez Alfonsín and M. Skałba**, [*Primes in numerical semigroups*](https://www.numdam.org/item/10.5802/crmath.104.pdf), Comptes Rendus Mathématique 358 (2020), 1001–1004. Theorem 1 gives a lower bound for sufficiently large $ab$. Conjecture 2 on p. 1003 concerns existence without a size threshold. The condition $a>2$ matters. Compare Remark 1 of Dai, Ding and Wang. Conjecture numbers differ between the two papers.
5. **T. Dai, Y. Ding and H. Wang**, [*Note on a conjecture of Ramírez Alfonsín and Skałba*](https://doi.org/10.1016/j.disc.2025.114671), Discrete Mathematics 349 (2026), no. 1, 114671. Theorem 1 was checked in the [authors' version, v4, 19 April 2025, pp. 1–2](https://arxiv.org/pdf/2411.09446v4#page=2). The authors count primes in $T$ up to the Frobenius number. Their proof invokes effective forms of the Siegel–Walfisz theorem and prime number theorem. The manuscript cites the implication separately from the proof developed in Sections 3–8.
6. **Y.-G. Chen and H. Zhu**, [*Primes of the form $ax+by$*](https://www.aimsciences.org/article/doi/10.3934/fcnt.2026002), Frontiers in Combinatorics and Number Theory 1 (2026), 16–25, published online 11 December 2025. The publisher's abstract states the strict lower bound $0.005d/\log d$ for the number of represented primes up to $d$ when $b>a\ge3$ and the generators are coprime. The paper uses this abstract-level statement. The associated conjectural inequalities are outside the argument.

The last two results give primes below $d$. Their stated global counts alone do not place a prime in the specific interval $(6d/7,8d/7]$. Conversely, the two-sided proof does not promise a prime below $d$ in general. For example, at $(a,b)=(4,9)$ the Apéry primes are $13,17,29,37$, with $d=23$. This example also shows why the interval in Theorem 1.2 has explicit range restrictions.

### Elementary estimates

7. **P. Tchebichef**, [*Mémoire sur les nombres premiers*](https://www.numdam.org/item/JMPA_1852_1_17__366_0.pdf), Journal de Mathématiques Pures et Appliquées (1) 17 (1852), 366–390, especially pp. 371–374. This is the historical comparison for the factorial combination with denominators $1,2,3,5,30$. Section 4 proves the estimates it needs. The distinct nine-term period-72 combination is verified directly over all residue classes. No attribution of this specific identity to Tchebichef is intended.
8. **D. M. Goldfeld**, [*A further improvement of the Brun–Titchmarsh theorem*](https://doi.org/10.1112/jlms/s2-11.4.434), Journal of the London Mathematical Society (2) 11 (1975), no. 4, 434–444. The [author's copy, Section 3, p. 436](https://www.math.columbia.edu/~goldfeld/Brun-Titchmarsh.pdf#page=3), gives a primary example of the Selberg square and weights for progressions. Section 7 proves the shifted interval bound used here, including the endpoint error. The paper does not import Goldfeld's final prime-counting theorem or claim to have consulted Selberg's original paper.

## What the formal statement covers

The 4,732-line Lean 4.33.1 proof establishes cancellation in the form required by the ordered question, the greatest degree of a surviving weight including attainment, and existence of an Apéry prime. The imported predicates use bounded representations and an additive predecessor condition. Section 9 gives the precise statement and identifies the declarations in the preserved proof.

The minimum-length identity, explicit quotient basis and ring interpretation are proved in the manuscript. Theorem 1.2 is also a paper deduction. For $a\ge31$ and $d>10^5$ the exclusion argument only uses absence of Apéry primes inside the chosen interval, whereas the formal contradiction hypothesis rules them out everywhere. Neither the interval nor a ring-valued theorem occurs in the final Lean type.

The proof uses real logarithms, elementary factorial bounds, periodic sums, finite character sums for $a=4,6$, a modulo-30 count and a shifted Selberg upper bound. It needs no prime number theorem, complex analysis or Riemann hypothesis. The numerical checks in the supplement use the actual proof arrays and the printed parameter tables. The verification record distinguishes saved Lean evidence from the independent checks made for this package.

## Search limits

The searches covered the exact question and revisions, the ordered triple with the Frobenius number, Apéry sets of projective monomial curves, regularity via sumsets, primes of the form $ax+by$, primes near the Frobenius number, period-72 factorial estimates and elementary upper-bound sieves for progressions. Searches by title, author and DOI were used to compare versions. A related asymptotic direction is [Ding, Zhai and Zhao, *On a conjecture of Ramírez Alfonsín and Skałba II*](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.1324/). The article does not use this asymptotic result. This comparison records the overlap found in the sources consulted. It cannot exclude other treatments of the same special family, interval or proof techniques.
