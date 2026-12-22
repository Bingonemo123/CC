# Descent in every window, from the 3-adic mixing in Tao's paper

**Status.** Theorem 22 below says: in every window `[X, X + 2^h)`, all but a proportion
`C_A / B^A` of the odd integers have a Syracuse iterate below `2^B (1 + X/2^h)`, for every
`A`. This removes the factor `sqrt(log n)` of `notes/first-passage.md` completely: the height
`(X/H)(log H)^p`, `p > 9.9911...`, of Corollary 13 there becomes `(X/H) Z` for any `Z` that tends to
infinity, and for `X = 0` it is Tao's theorem in natural density with a rate.

The proof is not self-contained. It uses three statements of

> T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*,
> Forum Math. Pi 10 (2022), e12; arXiv:1909.03562v5

as they are stated there (T1, T2, T3 below). T3 is the hardest step of that paper, its
Proposition 7.3. I read the paper for this (version 5 of the arXiv text). Everything else is
proved here, except the pair estimate (PE) used in the section "The share of an invariant
set in an octave", which is proved in `notes/pair-chain.md`. Lemma 18 is a version of Corollary 6.3 of the paper with explicit constants.
Lemma 19 and Theorem 20 are a small change in Sections 6 and 7 of the paper, of the kind
that its Remark 1.16 calls "plausibly attainable from the methods in this paper". Lemma 21
and Theorem 22 are the argument that turns it into a statement about windows.

Further consequences are in the later sections.

* A central limit theorem for the number of Syracuse steps that a window needs to come
  down (Corollary 26), and the law of the sum of the first `n` valuations for all `n` up to
  about `2.41 h` (Corollary 29).
* Every set of odd integers that is invariant under the Syracuse map has a natural density
  among the odd integers. A weighted average of its proportion below `2^B` gives the
  density up to `C_A B^{1-A}`, with constants that do not depend on the set (Theorem 32;
  that the density exists is in the 2026 literature, the bound is not). The proportion at
  the scale `2^L` satisfies a mean-value relation in `L` up to `C_A L^{-A}` (Corollary 31).
  The exact solutions of that relation include oscillations that lose half of their size
  only in 143 binary digits; the weighted average removes them, the raw proportion does
  not. Both are measured on the set of the integers whose orbit passes through 5.
* A rate for the raw proportion: among the odd integers up to `x` it is within
  `C (log x)^{-eta}` of the density, `eta = 1/28.6`, with `C` independent of the set
  (Theorem 41; Theorem 43 improves this to `eta = 0.0375`, and to every exponent below
  `1/(2 nu)` under the hypothesis D(nu), `||j log2 3|| >= c_0 j^{-nu}`; with D(nu) as the
  only information on `log2 3` the method gives no exponent above `1/(2 nu)`).
  The exponent comes from a measure of irrationality of `log2 3`.
* Averaged over one binary digit of the scale, the proportion is within `C (log x)^{-1/2}`
  of the density, and averaged `m` times within `C_m (log x)^{-m/2}`, with no Diophantine
  input about `log2 3` (Theorem 44; that `log2 3` is irrational is used, through
  Theorem 32, to identify the limit with the density).
* The handoff's hit counts on dyadic blocks: the proportion of the odd integers of a block
  that reach 1 within `h/delta + w sqrt(2h/delta^3)` odd steps tends to `d_1 Phi(w)`, where
  `d_1` is the natural density of the tree of 1 among the odd integers (Corollary 34). This
  is unconditional given T1 to T3; the number `d_1` is the only unknown.
* The levels of a tree (the starts that reach the root in exactly `j` odd steps): the sum
  of `1/N` over the level `j` converges to `(1/2) ln(4/3) = 0.1438` times the density of
  the tree, for every root (Theorem 46). The proportion of a block
  `[2^Lambda, 2^{Lambda+1})` that needs exactly `j` steps is a normal density in `Lambda`
  times a fixed function of the fractional part of `Lambda + j log2 3`, up to an error
  that is small in the mean over the scale (Theorem 47). This is the local form of
  Corollary 34, and it shows an oscillation with the budget that the distribution function
  hides. Measured on the trees of 1, 5 and 7.
* The three counts of the handoff, `C_R(D) + C_R(2D) - C_S(3D)`, for one window
  `D = [x, x + L)`: the hits of `3D` at budget `S` are three times the hits among the odd
  members of `2D` at budget `S + 1`, up to an error `O_A(L (log L)^{-A})` for every single
  window (Proposition 49). So the whole expression is a comparison of the even with the
  odd members of `2D`. For a set and its complement with true fates the two shortfalls
  add up to twice the imbalance between even and odd members (Corollary 50); measured for
  two real trees of the map `3n + 1` at windows of a fixed length, its mean is of the
  order `1/sqrt(K)` at `K` binary digits, with a constant that falls with the length
  (`1.1` at the length 64 for the orbits through 7). The measurements do not reach the
  window lengths of the handoff at large heights.
* The point masses of the paper's Syracuse random variables are sums over the levels of
  a tree (Proposition 51), and so bound the density of the tree from below:
  `d(P(a)) >= (2/(a ln(4/3))) limsup 3^n P(Syrac(Z/3^n Z) = a mod 3^n)` for `a` not on a
  cycle, and with the constant `1/(2 ln(4/3))` for `a = 1` (Corollary 52).
* How often an orbit visits an octave `[y, 2y)`: the mean number of points of the orbit in
  the octave and in a residue class `r` modulo `3^k` exists, and its lower limit as
  `y -> infinity` is at least `(ln 2 / ln(4/3)) P(Syrac(Z/3^k Z) = r)` for the odd points
  and twice that for all points (Theorem 54). This is the lower half of the "octave law"
  that Pratiher states as a conjecture. In particular the trees whose roots are the odd
  numbers of an octave have densities that add up to at least `2.409 - o(1)`. The upper
  half is not proved; it is a statement about returns to an octave from far below.
* What the missing upper half is. Let `D` be the set of the unbounded orbits. For the
  count of all points of the orbit in the octave, cut off at a fixed `M`, the mean is in
  the limit between `2/delta + d(D) - eps_3(M)` and `2/delta + M d(D)`, where `eps_3(M)` tends
  to 0 as `M` grows; for one residue class it is at most `2 rho(r)/delta + M d(D)`
  (Theorem 58). So the means of the cut-off counts are within `eps_1(M)` of the values of
  the octave law exactly when almost no orbit is unbounded, and the conjectured law
  implies that almost no orbit is unbounded (Corollary 59); whether `d(D) = 0` is open. Bounded orbits return to an octave from a
  factor `2^{sqrt(log2 y)/2}` below it with a density that tends to 0, and almost every
  orbit is unbounded or stays below `N^{1+o(1)}`.
* How the points in an octave are divided between invariant sets. Two starts at a small
  distance have orbits that meet, for most starts (the pair estimate (PE), proved in
  `notes/pair-chain.md` following a preprint of Petojević and Tamura). From it: for every
  set `G` of odd integers such that every odd `N >= N_0` is in `G` exactly when `Syr(N)` is,
  the mean of `1_G(N) min(g_y(N), M)` is in the limit between
  `d(G) (2 rho(r)/delta - eps_1(M))` and `d(G) 2 rho(r)/delta + M d(G cap D)`, and, if
  `d(G cap D) = 0`, equal to `d(G)` times a number that does not depend on `G`, up to `o(1)`
  (Theorem 62). So on a set of bounded orbits the octave law for cut-off counts holds
  with the factor `d(G)`; in each residue class the mean count per member is, in the
  limit, the same for all such sets of positive density; and the excess of Theorem 58 is
  carried by the unbounded orbits alone (Corollary 63). The step that does not use (PE) is an exact inequality: on a block,
  an invariant set is independent of the first `sigma` parities up to the proportion of
  the pairs at distance below `2^sigma` that have not met (Proposition 60).
* An upper bound for a single tree. Theorem 58 already gives
  `limsup_{a -> infinity} d(P(a)) <= d(D)`, which is void if `d(D) > 0`. For every single `a`:
  the first point of an orbit below a level `z` falls in any set of at most
  `z 2^{-11 sqrt(log2 z)}` numbers with density at most `C_A (log z)^{-A}` (Theorem 64), so
  `d(P(a)) <= C_A (log(m(a) + 1))^{-A}`, where `m(a)` is the least number whose orbit
  contains `a` (Corollary 65). The points with `d(P(a)) >= c` lie on the orbits of finitely
  many numbers; given Mazur's theorem, `d(P(a))` is small exactly when `m(a)` is large, and
  `d(P(a)) -> 0` is equivalent to the absence of unbounded orbits (Corollary 66). Measured at
  `2^20`, `2^24` and `2^28`: the largest `d(P(a))` of an octave `[y, 2y)` is between
  `2.2 y^{-1/2}` and `2.7 y^{-1/2}`, on the orbits of path records, as the model of Lagarias and Weiss predicts,
  and in the mean over each class of `a/m(a)` the trees follow the octave law. From below,
  the trees are not flat at the scale of single points: `y sum d(P(a))^2` and
  `y max d(P(a))` over the odd `a` of `[y, 2y)` tend to infinity (Corollary 67: from Theorem 54,
  with the class of `-1` for the maximum, and the non-square-integrability of the limit density
  of Tao's random variable for the sum of squares).
* Where the orbits of two independent random starts meet: at `a`, not on a cycle, with
  the pair density `d(P(a))^2 - sum_{Syr(p) = a} d(P(p))^2` (Lemma 68). The proof uses
  `d(P(a)) = sum_p d(P(p))`, a case of countable additivity that Theorem 64 supplies. Given
  Mazur's theorem, the conjecture is equivalent to "two random orbits meet with pair
  density 1" (Corollary 69). Up to the verification bound, the pairs of the tree of 1 that
  meet at height `z` or above have the pair density
  `sum_{p >= z > Syr(p)} d(P(p))^2 - sum_{1 < a < z <= Syr(a)} d(P(a))^2`. Measured, that is
  about `11/z` from `z = 2^17` to `2^26`. At the measured heights most of the mean number of
  common points in an octave comes from pairs that meet below it and whose common orbit
  climbs into it.
* An invariant set has the same density in every residue class modulo `3^k`, up to
  `C_A D_0^k (log x)^{-A}` for every `A` (Theorem 38). That the shares are equal is known
  for all moduli, with the rate `(log x)^{-1/2}` (Petojević and Tamura); the rate is what
  is added here. Their Problem 14.6 asks for improvements of this kind, with usable
  constants, which this does not have.

What has been checked, and by whom, is in the last section. Five independent reviews,
each of one part, cover Lemma 18 to Theorem 41. None found an error in a proof. They found
one defect in the statement of Lemma 21, three one-clause gaps in proofs, three tables or
examples that did not match their description, and a number of over-claims in the
remarks; all are corrected. The subsection "Sharper forms" (Lemma 42, Theorems 43 and 44)
was written after these reviews and has had a sixth review of its own, which found no
error and no gap in a proof, and eight points of wording, all applied. The section "The
levels of a tree" (Lemma 45, Theorems 46 and 47) has had a seventh review: no error and
no gap in a proof; three digits in two tables were wrong, and the table for Theorem 47
showed only the centre of the bell, with a wrong explanation of the remaining deviation;
all corrected. The section "Visits to an octave" (Lemma 53, Theorem 54, Corollary 55) has
had an eighth review: no error and no gap in a proof, and 13 points of wording, all
applied. The sections "The three counts of the handoff inside one window" (Lemma 48,
Proposition 49, Corollary 50) and "The levels of a tree and the Syracuse random
variables" (Proposition 51, Corollary 52) have had a ninth: no error in a statement or
in a proof. It found that the error term of Proposition 49 depended on the position of
the window, so that the summary's "for every single window" did not follow from it; the
reviewer gave the repair, which is now in the proof. It also found 13 points of wording,
two of them substantial: a remark concluded, from measurements at fixed window lengths,
that the handoff's inequality is false for the tree of 7, which those measurements do
not show; and the summary of Corollary 52 left out the hypothesis that excludes the
root 1, for which the constant is a quarter. All are corrected. A tenth review read the
section "The upper half of the octave law and the unbounded orbits" (Lemmas 56 and 57,
Theorem 58, Corollary 59) and found no error and no gap. It found nine points of wording:
one sentence inside the proof of Theorem 58 was false as written (it said that the points
of the orbit before `Syr(N)` are at least `Syr(N)`, which the start `N` need not be; the
conclusion drawn from it holds), the summary said "the octave law holds up to a term
between `d(D)` and `M d(D)`" where the lower bound is proved only for the count of all
points and with an error `eps_3(M)`, and three digits of the renewal sum in the checking
log were partial sums. All are corrected. An eleventh review read the section "The share
of an invariant set in an octave" (Proposition 60, Lemma 61, Theorem 62, Corollary 63) and
found no error. It found one gap between the results and what the remarks and summaries
said they give (the bounds (a), (b) of Theorem 62 have the slack `eps_1(M)`, which at the
measured cut-offs exceeds the value itself, so "the same count per member" did not
follow); the reviewer gave the repair, now Theorem 62 (d), (e). It found eleven points of
wording, all applied. The pair estimate (PE) that the section uses is proved in
`notes/pair-chain.md`, whose proof has had a review of its own (no error; one case
missing in an older lemma, now added). The section "Upper bounds for the density of a
tree" (Theorem 64, Corollaries 65 and 66) has had a twelfth review: no error and no gap in a
proof. It found that part of Corollary 66 (that `d(D) = 0` gives `d(P(a)) -> 0`, and the
exclusion of a trunk) already follows from Theorem 58, so that the section's first sentence
("nothing above gives an upper bound for a single tree") was false; and eleven points of
wording, notation and measurement. All are applied; the section now says what is new. Corollary 67, added after that review,
and the remark on the decay of Tao's coefficients before Theorem 20 have had a thirteenth
review. It found no error in the proof of Corollary 67 or in the exact values, fits and
algebra of the remark. It found three over-claims in remarks:
* that the measured sum of squares grows like `<rho_k^2>_k`;
* that the scan at the frequencies `2^j` gave the maximum over all frequencies beyond
  `n = 17`;
* that the measured decay sizes the error terms at computable heights.

It also found six points of wording and measurement, among them the Monte Carlo value at
`n = 40`. All are applied. After that review the remark was rewritten with exact values up
to `n = 1000` (`src/chi_pow2.py`), which show exponential decay at a rate close to the
large-deviation constant `I(log2 3)`. That rewritten remark has had a fifteenth review. It
found no error and reproduced every value, the identity and the floating point at
`n = 1000`. It found eleven minor points, all applied; the main ones were:
* the range of the location of the maximum;
* "looks like a power" up to `n = 100`, true only up to about 20;
* a fit quality that depended on the grid;
* that the data alone do not single out the rate `I`;
* that the series heuristic hid a cancellation.

The section "Where two
independent orbits meet" (Lemma 68, Corollary 69 and the remarks) has had a fourteenth review.
It found no error and no gap, and verified the finite forms of the identities by brute force
on all pairs of odd starts below `2^11`. It reproduced every measurement. It found thirteen
minor points, all applied:
* the remark on what would be needed over-claimed and contradicted the measurement of
  first passages;
* a claim about pairs of invariant sets needed them to be disjoint;
* the exclusion of `z^{-1+eps}` depended on the estimator;
* the octave table hid that its total is not monotone;
* the heuristic for the constant missed the residue classes, which account for the whole
  gap.

The note on the plateau handoff, `notes/plateau.md`, is checked by me only.
Everything rests on
Proposition 7.3 of the paper, which neither I nor the reviewers re-proved.

For `X = 0` (natural density, any threshold) the conclusion is not new. Petojević and
Tamura (arXiv:2611.39424, Corollary 12.27) derive it from Tao's theorem by a comparison of
logarithmic and natural density for invariant sets, and attribute it to earlier preprints
(see `notes/literature-2026.md`). That route uses invariance and gives no statement for a
window `[X, X + H)` with `H` much smaller than `X`, and no rate of the form `(log Z)^{-A}`,
as far as the paper I read goes. I have not read the earlier preprints.

## Notation

`Syr(N)` is the largest odd divisor of `3N + 1`, for odd `N >= 1`. For a tuple
`a = (a_1, ..., a_n)` of positive integers, `|a| = a_1 + ... + a_n` and
`a_[i,j] = a_i + ... + a_j`. As in the paper,

    F_n(a) = sum_{m=1}^{n} 3^{n-m} 2^{-a_[m,n]},        Aff_a(x) = 3^n 2^{-|a|} x + F_n(a),

and `a^(n)(N)` is the tuple of the first `n` valuations of the Syracuse orbit of `N`, so that
`Syr^n(N) = Aff_{a^(n)(N)}(N)`. Reduction modulo `3^k` is the ring homomorphism from `Z[1/2]`
to `Z/3^k`. `Geom(2)^n` is a tuple of `n` independent variables with `P(a = k) = 2^{-k}`,
`k >= 1`; I write `p_n(t) = P(|Geom(2)^n| = t) = binom(t-1, n-1) 2^{-t}` for `n >= 1`, and
`p_0(t) = 1[t = 0]`. For a function `c` on `Z/3^n` and `0 <= m <= n`,

    Osc_{m,n}(c) = sum_{Y in Z/3^n} | c(Y) - 3^{m-n} sum_{Y' = Y mod 3^m} c(Y') |.

`||P - Q||` is the sum of `|P(w) - Q(w)|` over all points `w` (twice the total variation
distance). `log2 3 = 1.58496...`. `C_A`, `C'_A` stand for constants that depend on `A` only;
they are not the same at each occurrence.

Two elementary identities are used throughout.

    F_{n+M}(a'', a) = 3^n 2^{-|a|} F_M(a'') + F_n(a)      (a'' of length M, a of length n),   (1)
    F_N(c) mod 3^M  =  F_M(c_{N-M+1}, ..., c_N) mod 3^M    (M <= N).                          (2)

Both are read off from the definition. With the variables in reverse order,
`F_n(a_n, ..., a_1) = sum_{i=1}^{n} 3^{i-1} 2^{-a_[1,i]}`, which the paper calls `X_n`.

## What is taken from the paper

**T1** (Lemma 2.1). For odd `N >= 1` and `n >= 0`, `a^(n)(N)` is the unique tuple `a` of `n`
positive integers for which `Aff_a(N)` is an odd positive integer.

**T2** (Lemma 2.2, case of `Geom(2)`). With `G_n(x) = exp(-x^2/n) + exp(-|x|)` there are
absolute constants `C, c > 0` with `p_n(L) <= C (n+1)^{-1/2} G_n(c (L - 2n))` and
`P( | |Geom(2)^n| - 2n | >= lambda ) <= C G_n(c lambda)`.

**T3** (Section 7.1, Lemma 7.2 and Proposition 7.3). Let `n >= 1`, let `xi` in `Z/3^n` be
not divisible by 3, and `chi(x) = exp(-2 pi i xi (x mod 3^n)/3^n)` for `x` in `Z[1/2]`. Put
`f(x, b) = E( chi(x (2^{a_2} + 3)) | a_1 + a_2 = b )` for `(a_1, a_2) = Geom(2)^2`. Then
`|f| <= 1`, and there are an absolute constant `eps > 0` and a set `W = W_{n,xi}` of "white"
points of `{1, ..., floor(n/2)} x Z` such that

  (a) `|f(3^{2j-2} 2^{-l}, 3)| <= exp(-eps^3)` whenever `(j, l)` is white (Lemma 7.2);

  (b) for independent `b_1, b_2, ...` with `P(b = k) = (k-1) 2^{-k}`, `k >= 2`, and every
      `A > 0`,

          E exp( -eps^3 #{ j <= n/2 : b_j = 3, (j, b_[1,j]) in W } )  <=  C_A n^{-A}

      with `C_A` independent of `n` and `xi` (Proposition 7.3).

Proposition 7.3 is the main estimate of the paper (its Sections 7.2 to 7.4). Nothing of its
proof is used here, only the statement. The paper stresses that the bound is uniform in `n`
and `xi` (first paragraph of its Section 7).

## Lemma 18 (3-adic separation of offsets)

Let `n >= 2`, `Lambda = log2 n`, `C >= 2`, `k >= 0`, and let `l` be an integer with
`l <= n log2 3 - 3 C^2 Lambda`. Then the residues `F_{k+1}(a_{k+1}, ..., a_1) mod 3^n` are
distinct for distinct tuples `(a_1, ..., a_{k+1})` of positive integers with

    a_[1,k+1] = l      and      a_[1,j] >= 2j - C ( sqrt(j Lambda) + Lambda )   for 1 <= j <= k + 1.

This is a version of Corollary 6.3 of the paper, with one-sided hypotheses, logarithms to
base 2 and explicit constants. I give the proof because the proof in the paper does not
close for `l` near the upper end `n log 3/log 2 - (1/2) C_A^2 log n` of its range (6.8): there
are tuples satisfying its (6.12) and (6.13) for which the integer in its (6.14) exceeds
`3^n` (the reviewer of this part built such tuples in exact arithmetic, for instance for
`n = 3000`, `C_A = 5`). The reason is that the largest value of
`C_A sqrt(j log n) - (2 - log2 3) j` over `j` is `0.602 C_A^2 log n`, more than the
`0.5 C_A^2 log n` that the upper end of (6.8) provides. Either a tighter upper end (the events
`E_k`, `B_k` of the paper give `l <= threshold + C_A log n`, which suffices) or, as here, a
larger multiple of `C^2 Lambda` in the threshold repairs it. Proposition 1.14 of the paper is
not affected. Whether the statement of Corollary 6.3 fails in the range (6.8) I do not know;
only its proof does.

*Proof.* `F_{k+1}(a_{k+1}, ..., a_1) = sum_{j=1}^{k+1} 3^{j-1} 2^{-a_[1,j]}`, so

    N(a) = 2^l F_{k+1}(a_{k+1}, ..., a_1) = sum_{j=1}^{k+1} 3^{j-1} 2^{l - a_[1,j]}

is a positive integer. By the hypothesis and `C sqrt(j Lambda) <= j/5 + (5/4) C^2 Lambda`,

    N(a) <= 2^l 2^{((5/4) C^2 + C) Lambda} (1/3) sum_{j>=1} (3 / 2^{1.8})^j <= 2.08  2^l  n^{(5/4) C^2 + C}
         <= 2.08  3^n  n^{-((7/4) C^2 - C)}  <  3^n,

since `3/2^{1.8} = 0.8615...`, `2^l <= 3^n n^{-3 C^2}`, `(7/4) C^2 - C >= 5` and `n >= 2`. If
two such tuples `a`, `a'` give the same residue modulo `3^n`, then `N(a) = N(a')` modulo
`3^n` (both have the same `l`), hence `N(a) = N(a')` as integers, hence
`F_{k+1}(a_{k+1}, ..., a_1) = F_{k+1}(a'_{k+1}, ..., a'_1)` in `Z[1/2]`. The map is injective
(Lemma 6.2 of the paper): the 2-adic valuation of `sum_j 3^{j-1} 2^{-a_[1,j]}` is
`-a_[1,k+1]`, attained by the last term only; this gives `a_[1,k+1]`, and after removing the
last term the same argument gives `a_[1,k]`, and so on. ∎

## Lemma 19 (decay of the characteristic function with a weight on the sums)

Let `n >= 1`, `xi` not divisible by 3 and `chi` as in T3. Let `(a_1, ..., a_n) = Geom(2)^n`
and `X_n = sum_{i=1}^{n} 3^{i-1} 2^{-a_[1,i]}`. Let `0 <= p <= n` and let `G` be a complex
function of the two sums `(a_[1,p], a_[p+1,n])` with `|G| <= 1`. Then for every `A > 0`

    | E( chi(X_n) G ) |  <=  C_A n^{-A},

with `C_A` independent of `n`, `xi`, `p` and `G`.

*Proof.* Suppose first that `p` is even. Put `b_j = a_{2j-1} + a_{2j}` for `j <= n/2`. As in
Section 7.1 of the paper,

    X_n = sum_{j <= n/2} 3^{2j-2} 2^{-b_[1,j]} (2^{a_{2j}} + 3)   ( + 3^{n-1} 2^{-b_[1,(n-1)/2] - a_n}  if n is odd ),

the `b_j` are independent with the law in T3(b), and once all the `b_j` (and `a_n`, if `n` is
odd) are fixed, the `a_{2j}` are independent. Hence

    E( chi(X_n) | b_1, b_2, ..., [a_n] ) = prod_{j <= n/2} f(3^{2j-2} 2^{-b_[1,j]}, b_j)  x  (a factor of modulus 1 if n is odd).

Since `p` is even, `a_[1,p] = b_[1,p/2]` and `a_[p+1,n]` is the sum of the other `b_j` (and of
`a_n`): `G` is a function of the conditioning variables. So

    | E( chi(X_n) G ) |  <=  E prod_j | f(3^{2j-2} 2^{-b_[1,j]}, b_j) |
                         <=  E exp( -eps^3 #{ j : b_j = 3, (j, b_[1,j]) in W } )  <=  C_A n^{-A}

by `|f| <= 1`, T3(a) and T3(b). This is the paper's proof of its Proposition 7.1, in which
the absolute value is taken after conditioning on the `b_j`; the weight `G` does not disturb
it.

Now let `p` be odd, so `n >= 1` and `p >= 1`. If `n = 1` the bound is trivial. Otherwise
condition on `a_1`. With `a' = (a_2, ..., a_n)` and `X' = sum_{i=1}^{n-1} 3^{i-1} 2^{-a'_[1,i]}`
we have `X_n = 2^{-a_1} (1 + 3 X')`, so

    chi(X_n) = chi(2^{-a_1})  exp( -2 pi i xi' (X' mod 3^{n-1}) / 3^{n-1} ),      xi' = xi 2^{-a_1} mod 3^{n-1},

and `xi'` is not divisible by 3. Given `a_1`, `G` is a function of `(a'_[1,p-1], a'_[p,n-1])`
and `p - 1` is even. The first case, for `n - 1` variables, gives
`|E( chi(X_n) G | a_1 )| <= C_A (n-1)^{-A} <= 2^A C_A n^{-A}` for every value of `a_1`. ∎

*How fast the decay is, measured* (`src/syrac_fourier.py`, exact over all frequencies for
`n <= 17`; `src/chi_pow2.py`, exact at single frequencies for every `n`). Tao's bound
`C_A n^{-A}` is the source of every rate `(log x)^{-A}` in this file, and its constants are
not computed.

*An exact algorithm for one frequency.* In the recursion
`chi_k(xi) = sum_a 2^{-a} e(-u_a/3^k) chi_{k-1}(u_a mod 3^{k-1})`, `u_a = xi 2^{-a} mod 3^k`,
the frequency reached at level `k` is `xi 2^{-s} mod 3^k`, where `s` is the sum of the
valuations used so far. So `G_k(s) = chi_k(xi 2^{-s})` satisfies
`G_k(s) = sum_{a >= 1} 2^{-a} P_k(s + a) G_{k-1}(s + a)` with explicit phases `P_k`. That is a
one-sided geometric filter, and it costs `O(n S)` operations for `s <= S`. The only
approximation is the cut at `S = 2n + 25 sqrt(n) + 150`, which drops paths of probability
below `10^{-68}` for every `n` up to 1000, far below the values computed.

The program agrees with the FFT for `n <= 17`. A 60-digit evaluation at `n = 60` and 100
agrees to all printed digits, also for values of order `10^{-25}`. The independent review
evaluated `n = 1000` with 30 and 50 digits: double precision agrees to about `10^{-14}`
relative, both at the maximum (`4.03 * 10^{-28}`) and for `|chi_1000(1)| = 2.1 * 10^{-245}`.

*Where the maximum sits.* Since 2 is a primitive root modulo `3^n`, every primitive `xi` is
`+-2^j` for some `j` modulo `2 * 3^{n-1}`. For `n <= 17` the largest primitive coefficient is
attained at `xi = +-2^j` with `0 <= j <= n log2 3`. For every `n` computed from 12 to 1000,
`n log2 3 - j` is between 4.6 and 7.3, and between 5.2 and 7.3 for `n >= 14` (the review, on a
dense grid of `n`). So `2^j` is `3^n/90` within a factor 2.5. The best primitive `xi` not of the form `+-2^j` with `j <= n log2 3 + 3` reaches 0.74
of the maximum at `n = 10` and 0.68 at `n = 17` (the review's computation).

Beyond `n = 17` not every frequency can be checked. At `n = 20`, 30 and 40 the maximum over
`j` from `-3n` to `4n` is at the same place. The frequencies `r 2^j` (the 42 odd `r` from 5 to
127 prime to 3, `j` from `-10` to `n log2 3 + 3`) reach at most 0.42, 0.35 and 0.33 of it, and
decay faster. 1000 values of `j` drawn uniformly modulo `2 * 3^{n-1}` give at most
`1.4 * 10^{-4}`, `1.7 * 10^{-6}` and `2.2 * 10^{-9}` (the review's own draw: `1.1 * 10^{-4}`,
`3.3 * 10^{-7}` and `1.3 * 10^{-9}`). So the entries below are the maximum over
these families, and very probably the maximum over all primitive frequencies; that is not
proved.

| `n` | 5 | 10 | 15 | 20 | 30 | 40 | 60 | 100 | 200 | 400 | 700 | 1000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `max` | 0.1293 | 0.03828 | 0.01628 | 0.008885 | 0.003288 | 0.001383 | 2.83e-4 | 1.59e-5 | 2.73e-8 | 2.30e-13 | 8.88e-21 | 4.03e-28 |
| decay per step from the previous column | | 0.243 | 0.171 | 0.121 | 0.099 | 0.087 | 0.079 | 0.072 | 0.064 | 0.058 | 0.057 | 0.056 |

My earlier Monte Carlo values agree within their errors, except that the one at `n = 40`
was 6% high. The independent review's value at `n = 40`, `0.00138 +- 0.00004`, is right:
the exact value is 0.0013832.

*The decay is exponential.* Up to about `n = 20` the maximum looks like `n^{-2.1}`, which is
what an earlier Monte Carlo version of this remark reported. From 20 to 100 the local power
exponent already grows, from 2.7 to 5.6, and the exact values up to 1000 show the shape
plainly.
* The decay per step falls to `0.0597` between `n = 200` and 250, `0.0572` between 400 and 500,
  and `0.0563` between 800 and 1000.
* A free fit `C n^{-beta} e^{-c n}` to the values from `n = 300` to 1000 gives `c = 0.0553` to
  `0.0554` on every window tried, with `beta` about 0.8. The root-mean-square error of the
  logarithm is 0.0025 on a dense grid of `n` (0.0007 on the grid 300, 400, ..., 1000). What is
  left is an oscillation of about 0.5% with the fractional part of `n log2 3`.

The fitted rate is close to

    I(log2 3)  =  log2 3 * ln(2 (log2 3 - 1)/log2 3)  -  ln(log2 3 - 1)  =  0.054979,

the rate of large deviations of `P(a_1 + ... + a_n <= n log2 3)`. That is the probability
that the Syracuse orbit grows over `n` steps. It is 0.8% above it, and the data alone do not
single out `I`:
* with the rate fixed at `I`, the fit is markedly worse (root-mean-square error 0.014), and
  the exponent of the prefactor drifts from 0.95 to 1.2;
* the excess of the local rate over `0.0550`, times `n`, rises from about 0.95 to 1.22 between
  `n = 300` and 1000, where a pure power prefactor would give a constant.

The link to `I` rests on the heuristic below, which starts from an exact identity found in
the independent review. Index the letters so that
`Y_n = sum_i 3^{n-i} 2^{-T_i}` with `T_i = a_i + ... + a_n`. For `xi = 2^j` let `m` be the
largest `i` with `T_i > j`. The terms `i <= m` of `xi Y_n/3^n = sum_i 2^{j-T_i}/3^i` add up,
modulo 1 and as a phase modulo `3^m`, to `2^d Y'_m/3^m` with `0 <= d < a_m`, where `Y'_m` is
the Syracuse variable of the first `m` letters. By the memorylessness of the geometric law,
`2^d Y'_m` is distributed as `Y_m`. Hence

    chi_n(2^j)  =  sum_m w_m chi_m(1),      w_m = E[ e(-sum_{i>m} 2^{j-T_i}/3^i) ; T_{m+1} <= j < T_m ],      sum_m |w_m| <= 1

(checked numerically to `10^{-15}` relative by two reviews). At the maximizing `j`,
`sum |w_m|` is 0.8 to 0.94.

*An upper-bound heuristic.* For `j` near `n log2 3` the event `m = k` asks the last `n - k`
letters to sum to at most `j`. Its probability is about `e^{-I n} (log2 3 - 1)^{-k}`, up to a
factor of order `n^{-1/2}` and a correction of about `e^{-1.36 k^2/n}`, since
`I - x I'(x) = -ln(x - 1) = 0.536` at `x = log2 3`. The coefficient `|chi_k(1)|` decays faster
per step: 0.574 between `k = 100` and 200, 0.560 between 500 and 1000. If it keeps decaying
faster than `(log2 3 - 1)^k`, which is not proved, the triangle inequality bounds
`|chi_n(2^j)|` by `e^{-I n}` times a power of `n`. The terms do not simply add, though.
* The terms that carry `chi_n` are those with `m` from about 3 to 50.
* Their phases are not small: `|w_m|/P(m)` is between `10^{-4}` and 0.3, and falls like `1/n`
  at fixed `m`.
* `sum_m |w_m| |chi_m(1)|` exceeds `|chi_n|` by a factor 4.8 to 10.9 for `n` from 100 to 1000,
  so these terms partly cancel.

That cancellation is what makes the approach to the rate slow (the review's profiles).

*A lower-bound heuristic.* The term `m = 0`, in which no letter exceeds `j`, has size about
`e^{-I n} n^{-1.6}` (measured in the review). That is close to the `n^{-3/2}` of a ballot-type
condition: those paths must have `T_1 <= j`, and their walk `sum_{l < i} (a_l - log2 3)` must
stay below its final value plus a constant. Its phases are not near 1 (the term `i = 1` is
1/3 or 2/3 modulo 1), and it is only 0.25% to 0.9% of `|chi_n|` at the computed `n`. Still,
heuristically, no bound `C e^{-c n}` with `c > I(log2 3)` can hold for all primitive `xi`,
unless the other terms cancel this one. If they do not, the fitted 0.0554 is an effect of the
finite range.

*Conjecture* (from these computations, not proved):
`max_{3 ∤ xi} |chi_n(xi)| = e^{-(I(log2 3) + o(1)) n}`.

Tao proves decay faster than every power. I found no proof of an exponential bound in the
literature, only claimed refinements of the power in unrefereed notes. An unrefereed 2026
computation by T. Toguchi (the GitHub repository `toguchitaku/syrac-extremal-fourier`, known
to me only from a summary) takes the maximum over all frequencies up to `n = 21`. It fits
`n^{-2.1}` on `n = 9` to 21, which agrees with the above.

These measurements do not make the error terms here effective. The proofs use Tao's bound
with `n` of the order `(log x)^{1/8}` (Corollary 31), so at every computable height `n <= 3`.
There `|chi_n|` is about 0.25 and the bounds are void (remark after Corollary 31). An
exponential bound with an explicit constant would be a different input. I have not worked
out what the proofs here would give with it.

## Theorem 20 (fine-scale mixing jointly with the sums)

For every `A > 0` there is a constant `C_A` with the following property. Let
`1 <= m <= n`, `0 <= p <= n`, let `g_1, g_2 : Z -> [0, 1]`, let `(a_1, ..., a_n) = Geom(2)^n`,
`X_n` as in Lemma 19, and

    gamma(Y) = E( 1[X_n = Y mod 3^n]  g_1(a_[1,p])  g_2(a_[p+1,n]) ),      Y in Z/3^n.

Then `Osc_{m,n}(gamma) <= C_A m^{-A}`.

With `g_1 = g_2 = 1` this is Proposition 1.14 of the paper. With `p = n` and `g_1` the
indicator of one value `t` it says that the offset is mixed at fine scales *jointly with
the sum* `|a|`. The bound is absolute: it is for the measure `P(X_n = Y, |a| = t)`, and says
something about the conditional law given `|a| = t` only where `p_n(t)` is much larger than
`m^{-A}`. Lemma 21 uses it in the absolute form. It is a property of the whole affine map
`Aff_a` of the kind that Remark 1.16 of the paper asks for (the remark does not formulate
one).

*Proof.* I follow Section 6 of the paper and mark the changes. `Osc` is a seminorm and
`Osc_{m,n}(c) <= 2 sum_Y |c(Y)|`; in particular `Osc_{m,n}(gamma) <= 2`, so the claim is
trivial for bounded `m`.

*Step 1: the range `0.9 n <= m <= n`.* I show `Osc_{m,n}(gamma) <= n^{-A}` for
`n >= n_0(A)`. Here "for large `n`" always means: for `n` above a threshold that depends on
`A` only, and `n_0(A)` is the largest of these thresholds; none of them depends on `m`, `p`,
`g_1` or `g_2`. Put `Lambda = log2 n`. Fix `C = C(A) >= 3` so large that the event

    E :   | a_[i,j] - 2 (j - i + 1) | <= C ( sqrt((j - i + 1) Lambda) + Lambda )   for all 1 <= i <= j <= n

has `P(not E) <= n^{-A-1}` for large `n`; this is possible by T2 and the union bound over
the `n^2` pairs (the paper's (6.3); its (6.2) is centred at `2(j - i)`, which makes no
difference). Put `D = 4 C^2` and `tau = n log2 3 - D Lambda`. On `E`
we have `a_[1,n] > tau` for large `n`, so there is a unique `k` in `[0, n)` with

    a_[1,k] <= tau < a_[1,k+1].                                                             (3)

Let `B_k` be the event (3) (for different `k` these events are disjoint), `E_k` the event
that the inequalities of `E` hold for `1 <= i <= j <= k + 1`, and `H_{k,l}` the event
`a_[1,k+1] = l`. All three depend on `a_1, ..., a_{k+1}` only. On `E_k` and `B_k`:

  * `2k - C(sqrt(k Lambda) + Lambda) <= a_[1,k] <= tau`, so `k <= 0.8 n` for large `n`;
  * `tau < l = a_[1,k+1] <= tau + a_{k+1} <= tau + 2 + 2 C Lambda <= n log2 3 - 3 C^2 Lambda`;
  * the tuple `(a_1, ..., a_{k+1})` satisfies the hypotheses of Lemma 18.

One more event is needed for the weight: if `p <= k + 1`, let `H'_{l'}` be the event
`a_[1,p] = l'`; on `E_k` at most `n` values of `l'` occur. If `p > k + 1`, let `H'_{l'}` be
the sure event (one value of `l'`).

For an event `F` write `gamma_F(Y) = E( 1[X_n = Y] g_1 g_2 1_F )`; then
`Osc(gamma_F) <= 2 P(F)`. Since `gamma = gamma_{not E} + sum_k gamma_{E, B_k}` and
`gamma_{E, B_k} = gamma_{E_k, B_k} - gamma_{E_k, B_k, not E}`, and the `B_k` are disjoint,

    Osc_{m,n}(gamma) <= 4 P(not E) + sum_{k, l, l'} Osc_{m,n}(eta_{k,l,l'}),
    eta_{k,l,l'}(Y) = E( 1[X_n = Y] 1[E_k, B_k, H_{k,l}, H'_{l'}] g_1(a_[1,p]) g_2(a_[p+1,n]) ),

where the sum is over at most `n^3` triples with `k <= 0.8 n` and `l` as above. It suffices
to prove `Osc_{m,n}(eta) <= n^{-A-4}` for each such `eta = eta_{k,l,l'}`.

By Cauchy's inequality and Plancherel's theorem on `Z/3^n` (the paper's (6.10) and the
displays after it),

    Osc_{m,n}(eta)^2  <=  sum over xi not in 3^{n-m} Z/3^n of  | eta^(xi) |^2,
    eta^(xi) = E( chi_xi(X_n) 1[E_k, B_k, H_{k,l}, H'_{l'}] g_1 g_2 ),

where `chi_xi(x) = exp(-2 pi i xi (x mod 3^n)/3^n)`. On `H_{k,l}`,

    X_n = F_{k+1}(a_{k+1}, ..., a_1) + 3^{k+1} 2^{-l} X',        X' = sum_{r=1}^{n''} 3^{r-1} 2^{-a'_[1,r]},

with `n'' = n - k - 1` and `a' = (a_{k+2}, ..., a_n)`; the blocks `(a_1, ..., a_{k+1})` and
`a'` are independent. The weight also splits. If `p <= k + 1`, then on `H_{k,l}` and
`H'_{l'}` it equals `g_1(l') g_2(l - l' + a'_[1,n''])`. If `p > k + 1`, it equals
`g_1(l + a'_[1,p-k-1]) g_2(a'_[p-k,n''])`. In both cases it is a constant in `[0, 1]` times a
function `G_2` of `a'` with values in `[0, 1]` that depends on `a'` only through the two
sums `a'_[1,q]` and `a'_[q+1,n'']` for one `q`. Therefore `eta^(xi) = U(xi) V(xi)` with

    |U(xi)| <= | E( chi_xi(F_{k+1}(a_{k+1}, ..., a_1)) 1[E_k, B_k, H_{k,l}, H'_{l'}] ) |,
    V(xi)   =  E( chi_xi( 3^{k+1} 2^{-l} X' ) G_2 ).

*Bound for `V`.* Let `xi` not lie in `3^{n-m} Z/3^n`; write `xi = 3^j xi_1` with
`0 <= j < n - m <= 0.1 n` and `xi_1` not divisible by 3. Put `v = n'' - j`; then
`v >= n - 0.8 n - 1 - 0.1 n >= n/20` for `n >= 20`. We have
`chi_xi(3^{k+1} 2^{-l} x) = exp(-2 pi i xi_2 (x mod 3^v)/3^v)` with `xi_2 = xi_1 2^{-l} mod 3^v`,
which is not divisible by 3, and `X' mod 3^v` depends on `a'_1, ..., a'_v` only: it is the
`X_v` of these variables. Averaging `G_2` over the last `j` variables gives a function with
values in `[0, 1]` of `(a'_[1,q'], a'_[q'+1,v])` with `q' = min(q, v)`. So Lemma 19 applies
with `v` variables and gives `|V(xi)| <= C'_{A'} v^{-A'} <= C'_{A'} (n/20)^{-A'}` for every
`A'`. (In the paper this is the place where Proposition 1.17 is applied; the weight `G_2` is
the only difference.)

*Bound for `U`.* By Plancherel's theorem,

    sum over all xi of |U(xi)|^2 <= 3^n sum_Y P( F_{k+1}(a_{k+1}, ..., a_1) = Y mod 3^n, E_k, B_k, H_{k,l}, H'_{l'} )^2.

By Lemma 18 each `Y` comes from at most one tuple `(a_1, ..., a_{k+1})`, and a tuple has
probability `2^{-l}`; the extra event `H'_{l'}` only removes tuples. So the right side is at
most `3^n 2^{-l} <= 2^{D Lambda} = n^D`, as at the end of Section 6 of the paper.

Together: `Osc_{m,n}(eta)^2 <= C'_{A'}{}^2 (n/20)^{-2A'} n^D`, which is at most `n^{-2A-8}` for
`A' = A + 5 + D/2` and large `n`. Hence `Osc_{m,n}(gamma) <= 4 n^{-A-1} + n^{-A-1} <= n^{-A}`.

*Step 2: all `m`.* For `m <= n' <= n` let `gamma'` be the push-forward of `gamma` to
`Z/3^{n'}`. Since `X_n mod 3^{n'}` is the `X_{n'}` of `a_1, ..., a_{n'}`,

    gamma'(Y') = E( 1[X_{n'} = Y'] G' ),     G' = E( g_1(a_[1,p]) g_2(a_[p+1,n]) | a_1, ..., a_{n'} ).

If `p <= n'`, `G' = g_1(a_[1,p]) g_2'(a_[p+1,n'])` with
`g_2'(s) = E g_2(s + |Geom(2)^{n-n'}|)`; if `p > n'`, `G'` is a function `g_1'(a_[1,n'])`
with values in `[0, 1]`. In both cases `gamma'` is of the form in the theorem, with `n'` in
place of `n`. For any function, `Osc_{m,n}(gamma) <= Osc_{n',n}(gamma) + Osc_{m,n'}(gamma')`.
Let `m >= max(20, n_0(A))`; for smaller `m` the claim is trivial. Take `m_0 = n` and
`m_{i+1} = max(m, ceil(0.9 m_i))` until `m_r = m`; since `m_i >= 20`, the sequence decreases
strictly and `m_i >= 1.05 m_{i+1}` except possibly at the last step. Step 1 applies to each
pair `(m_{i+1}, m_i)` and gives `Osc_{m,n}(gamma) <= sum_i m_i^{-A} <= C m^{-A}`. ∎

## The model laws

For a real interval `I = [u, u + l)` with `u >= 0`, an integer `M >= 0` and a probability
law `nu` on `Z/3^M`, let `mu(I, nu)` be the probability law on the odd integers `y` of `I`
with `mu(y)` proportional to `nu(y mod 3^M)`. (For `M = 0` it is the uniform law on the odd
integers of `I`.)

A *tilted Syracuse law of level `M`* is a law on `Z/3^M` of the form

    nu(r) = E( g(|a''|) 1[ F_M(a'') = r mod 3^M ] ),      a'' = Geom(2)^M,

for a function `g >= 0` on the integers `s >= M` with `E g(|a''|) = 1`. Any number
`Theta >= sup_{s >= M} g(s)` is called a *tilt bound* of `nu`. (For `M = 0` the law is
trivial, `g(0) = 1`, and 1 is a tilt bound.)

## Lemma 21 (one stage)

Let `nu` be a tilted Syracuse law of level `M >= 0` with tilt `g` and a tilt bound `Theta`,
let `I = [u, u + l)` with real `u >= 0` and `l > 0`, let `n >= 1`, `1 <= M' <= n`, `beta >= n`,
and let `S` be a set of integers in `[n, beta]`. Put `K = l / (2^{beta+1} 3^M)` and assume
`K >= 4`. Let `y` have the law `mu(I, nu)`, and put `t = |a^(n)(y)|`, `y' = Syr^n(y)`. For `t`
in `S` put

    I'_t = 3^n 2^{-t} I,      g'_t(s) = p_{n-M'}(t - s) / p_n(t),      nu'_t = the tilted Syracuse law of level M' with tilt g'_t.

Then, with `q = P( |Geom(2)^n| not in S )`,

    sum_{t in S} sum_z | P(t = t, y' = z) - p_n(t) mu(I'_t, nu'_t)(z) |   +   | P(t not in S) - q |
        <=  16/K + Theta sum_{t in S} Osc_{M', n+M}(gamma_t),

where `gamma_t(R) = E( 1[F_{n+M}(a'', a) = R mod 3^{n+M}] 1[|a| = t] g(|a''|)/Theta )` for
independent `a'' = Geom(2)^M`, `a = Geom(2)^n`. By Theorem 20 each term of the last sum is
at most `C_A M'^{-A}`.

In words: after `n` Syracuse steps, the sum `t` of the valuations has the law it would have
for independent valuations, and given `t` in `S` the new point is again distributed like
`mu(I', nu')` on the image interval, with a new tilted Syracuse law of level `M'`. The values
of `t` outside `S` are treated as one state; for them the model has no law of `y'` (the
interval `I'_t` may contain no odd integer). The left side is at most 2, so the lemma
has content only when `K` is well above 8.

*Proof.* Let `a` be a tuple with `|a| = t`. With `c(a) = 2^t F_n(a)`, an odd integer,
`Aff_a(y) = (3^n y + c(a))/2^t`. By T1, `a^(n)(y) = a` exactly when this is an odd integer,
that is, when `y` lies in one residue class `y_0(a)` modulo `2^{t+1}`; the class consists of
odd numbers.

*(i) The pair (valuations, residue).* For `t <= beta` and `r` in `Z/3^M` let `S(a, r)` be the
set of odd `y` in `I` with `y = y_0(a) mod 2^{t+1}` and `y = r mod 3^M`. It is a progression
of difference `2^{t+1} 3^M` with `K_t - 1 <= |S(a, r)| <= K_t + 1` terms,
`K_t = l/(2^{t+1} 3^M) >= K`. The normalising sum of `mu(I, nu)` lies between
`l/(2 3^M) - 1` and `l/(2 3^M) + 1`. Hence

    (1 - 2/K) 2^{-t} nu(r)  <=  P( a^(n)(y) = a, y = r mod 3^M )  <=  (1 + 3/K) 2^{-t} nu(r).

*(ii) The image.* Given that `y` is in `S(a, r)`, it is uniform there, and `y' = Aff_a(y)`
is uniform on `Aff_a(S(a, r))`. Put `R(a, r) = F_n(a) + 3^n 2^{-t} r mod 3^{n+M}`. I claim

    Aff_a(S(a, r)) = { z odd : z = R(a, r) mod 3^{n+M} }  intersected with  Aff_a(I).

The inclusion from left to right is clear. Conversely, let `z` be odd, in `Aff_a(I)` and
congruent to `R(a, r)`. Then `2^t z - c(a) = 3^n r mod 3^{n+M}`, so `y = (2^t z - c(a))/3^n`
is an integer congruent to `r` modulo `3^M`; it lies in `I`; and
`3^n y = 2^t - c(a) mod 2^{t+1}` because `z` is odd, so `y = y_0(a) mod 2^{t+1}`.

`Aff_a(I) = I'_t + F_n(a)` and `0 < F_n(a) < 3^n`, less than the difference `2 3^{n+M}` of
the progression. So the set above and the set `L(R, I'_t)` of the odd `z = R mod 3^{n+M}`
in `I'_t` differ in at most two elements, and both have between `K_t - 1` and `K_t + 1`
elements. The uniform laws on them are at distance at most `4/(K - 1) <= 6/K`.

*(iii) First comparison.* Let `Q_1` be the following measure of mass `1 - q` on the pairs
`(t, z)` with `t` in `S`: `a` is `Geom(2)^n`, `r` has the law `nu`, independently, `t = |a|`,
and if `t` is in `S` then `y'` is uniform on `L(R(a, r), I'_t)`. For one pair `(a, r)` with
`|a| = t` in `S`, the true measure of `(a, r, y' = z)` is `pi U(z)` with
`pi = P(a^(n)(y) = a, y = r mod 3^M)` and `U` uniform on `Aff_a(S(a, r))`, and the model has
`w U'(z)` with `w = 2^{-t} nu(r)` and `U'` uniform on `L(R(a, r), I'_t)`. By (i) and (ii),
`|| pi U - w U' || <= |pi - w| + w ||U - U'|| <= (3/K + 6/K) w`. Summing over the pairs,

    sum_{t in S} sum_z | P(t = t, y' = z) - Q_1(t, z) |  <=  9/K.

Also, by (i), `P(t in S)` lies between `(1 - 2/K)(1 - q)` and `(1 + 3/K)(1 - q)`, so

    | P(t not in S) - q |  <=  3/K.

*(iv) The residue is a Syracuse offset.* In the model, given `t`, the residue `R(a, r)` has
the law `rho_t` of `F_n(a) + 3^n 2^{-t} r` for `a = Geom(2)^n` conditioned on `|a| = t` and
an independent `r` with law `nu`. Since `nu` is the law of `F_M(a'')` under the weight
`g(|a''|)`, identity (1) shows that `rho_t` is the law of `F_{n+M}(a'', a) mod 3^{n+M}` under
the weight `g(|a''|) 1[|a| = t]/p_n(t)`:

    rho_t = Theta gamma_t / p_n(t).

In the reversed order of the variables, `F_{n+M}(a'', a) = X_{n+M}(a_n, ..., a_1, a''_M, ..., a''_1)`,
and the weight is a function of the sum of the first `n` variables times a function of the
sum of the last `M`: the form of Theorem 20 with `p = n`, `g_1` the indicator of `t` and
`g_2 = g/Theta`.

*(v) Second comparison.* Let `nu'_t` be the push-forward of `rho_t` to `Z/3^{M'}` and
`rho_t^b(R) = 3^{M'-n-M} nu'_t(R mod 3^{M'})`, the law that agrees with `rho_t` modulo
`3^{M'}` and is uniform above. Then
`||rho_t - rho_t^b|| = Osc_{M', n+M}(rho_t) = Theta Osc_{M', n+M}(gamma_t)/p_n(t)`. Let `Q_2`
be `Q_1` with `rho_t` replaced by `rho_t^b`. Then
`||Q_1 - Q_2|| <= Theta sum_{t in S} Osc_{M', n+M}(gamma_t)`.

*(vi) Third comparison.* Under `Q_2` and given `t` in `S`, the probability of an odd `z` in
`I'_t` is `3^{M'-n-M} nu'_t(z mod 3^{M'}) / |L(z, I'_t)|`.
Under `mu(I'_t, nu'_t)` it is `nu'_t(z mod 3^{M'})` divided by a normalising sum between
`3^{n+M-M'}(K_t - 1)` and `3^{n+M-M'}(K_t + 1)`. The two differ by a factor between
`1 - 2/(K-1)` and `1 + 2/(K-1)`, so the two laws are at distance at most `2/(K-1) <= 4/K`,
and `Q_2` is within `4/K` of the measure `p_n(t) mu(I'_t, nu'_t)(z)` on `t` in `S`.

*(vii) The new coarse law.* By (2), `nu'_t` is the law of `F_{M'}` of the last
`M'` entries of `a` (here `M' <= n` is used), for `a = Geom(2)^n` conditioned on `|a| = t`.
The last `M'` entries of such a tuple take the value `a*` with probability
`2^{-|a*|} p_{n-M'}(t - |a*|)/p_n(t)` (for `M' = n` this is the convention `p_0(s) = 1[s = 0]`).
So `nu'_t` is the tilted Syracuse law of level `M'` with tilt `g'_t`.

Adding (iii), (v) and (vi) gives `9/K + 3/K + Theta sum Osc + 4/K`. ∎

The hypotheses are needed. If `S` is not inside `[n, beta]`, the inequality fails (the
reviewer of this part gave exact examples with intervals of non-dyadic length), and for
`M' > n` the push-forward `nu'_t` is in general not a tilted Syracuse law, so the lemma
could not be applied again.

## Theorem 22 (every window)

For every `A > 0` there is a constant `C_A` such that for all integers `h >= 1` and
`X >= 0` and every real `B >= 1`

    #{ N odd, X <= N < X + 2^h :  Syr^k(N) >= 2^B (1 + X/2^h) for all k >= 0 }  <=  C_A B^{-A} 2^h.

*Proof.* Fix `A >= 1`; for `A < 1` the claim follows from the case `A = 1`, since `B >= 1`.
The constants are chosen in this order: `C_1` (absolute, from T2), then `C_2 = C_2(A)`, then
`A' = 4 (A + C_2 + 2)`, then the constant `C_{A'}` of Theorem 20, and last `L_* = L_*(A)`,
which has to exceed finitely many thresholds named below. We may assume `B >= L_*`, since
otherwise the claim holds with `C_A = L_*^A`, and `B < h`, since otherwise
`2^B (1 + X/2^h) > N` for every `N` in the window.

*The stage rule.* A *state* is a triple `(L, M, Theta)`: the binary logarithm of the length
of an interval, a level, and a tilt bound. For a state with `L > B` put

    M'     = ceil( L^{1/4} ),
    beta   = floor( L - M log2 3 - A log2 L ) - 1,
    lambda = ceil( C_1 sqrt(A L log L) ),
    n      = floor( (beta - lambda)/2 ),
    S      = { t : |t - 2n| <= lambda }.

For `L >= L_*` and `M <= 2 L^{1/4}` we have `n >= lambda`, `M' <= n`, `S` inside `[n, beta]`,
`K = 2^L/(2^{beta+1} 3^M) >= L^A`, and, by T2, `P(|Geom(2)^n| not in S) <= L^{-A}` if `C_1` is
at least an absolute constant and `L >= L_*`. For `t` in `S` the next interval has the logarithm

    L' = L + n log2 3 - t,       0.75 L <= L' <= 0.85 L,

because `n = L/2 - O(L^{1/2} log L)` and `2 - log2 3 = 0.415...`. The next level is `M'`,
and `M' <= 2 L'^{1/4}`. The next tilt bound is

    Theta' = sup_s p_{n-M'}(s) / p_n(t)  <=  L^{C_2}       for t in S,

because `p_{n-M'}(s) <= 1` and, for `|t - 2n| <= lambda`,
`p_n(t) = (1/2) P( Bin(t-1, 1/2) = n-1 ) >= (1/(2t)) 2^{-(lambda+1)^2/(n-1)} >= L^{-C_2}`
(using `binom(N, k) >= 2^{N H(k/N)}/(N+1)` and `1 - H(1/2 + d) <= 4 d^2`).

*The process.* Start with `I_0 = [X, X + 2^h)`, `L_0 = h` (from here on `L_j` is the
logarithm of the length of `I_j`), `M_0 = 0`, `Theta_0 = 1`, and
`y_0 = N` uniform on the odd integers of `I_0`; this is exactly `mu(I_0, nu_0)` with the
trivial law `nu_0`. While `L_j > B`, apply the stage rule to the current state: with `n`,
`M'`, `beta`, `S` as above put

    t_{j+1} = |a^(n)(y_j)|,   y_{j+1} = Syr^n(y_j),   I_{j+1} = 3^n 2^{-t_{j+1}} I_j,   L_{j+1} = L_j + n log2 3 - t_{j+1},

and `M_{j+1} = M'`, `Theta_{j+1} = Theta'`. If `t_{j+1}` is not in `S` the process *fails* and
stops. Otherwise it continues until the first index `J` with `L_J <= B`. All parameters of
stage `j + 1` are functions of the history `(t_1, ..., t_j)`.

*The model.* For each `j` the model is a law on the pairs (history, `y_j`), not a process in
which `y_{j+1}` is a function of `y_j`. The history is drawn stage by stage: given
`(t_1, ..., t_j)`, not failed and with `L_j > B`, `t_{j+1}` is `|Geom(2)^n|` with the `n` of
the stage rule, and the history fails if `t_{j+1}` is not in `S`. Given a history that has
not failed, `y_j` has the law `mu(I_j, nu_j)`, where `nu_{j+1}` is the law `nu'_{t_{j+1}}` of
Lemma 21. All failed histories form one state, and a history with `L_j <= B` is carried
along unchanged.

*Comparison.* Let `e_j` be the distance `|| . ||` between the true and the model law of
`(history, y_j)` (failed histories included, as a single state). The stage is a
deterministic map applied to `(history, y_j)`, so applied to the two laws it does not
increase their distance; and applied to the model law of index `j` it gives, by Lemma 21
used for each history separately and by Theorem 20 (with `A'` in place of `A`), a law
within

    E_model ( 16 L_j^{-A} + Theta_j (2 lambda_j + 1) C_{A'} M'_j{}^{-A'} )

of the model law of index `j + 1`. So `e_{j+1}` is at most `e_j` plus this.
Here `Theta_j <= (L_j/0.75)^{C_2}`, `lambda_j <= L_j`, and `M'_j >= L_j^{1/4}`; with
`A' = 4 (A + C_2 + 2)` the last term is at most `L_j^{-A}` for `L_j >= L_*`. So each stage
adds at most `17 L_j^{-A}`. Along a history that has not failed, `L` decreases by a factor
at most `0.85` per stage and the stages that are run have `L_j > B`; so
`sum_j L_j^{-A} <= B^{-A}/(1 - 0.85^A)`, and `e_J <= C_3 B^{-A}`.

*Conclusion.* In the model, a history fails with probability at most
`sum_j L_j^{-A} <= C_3 B^{-A}`, and otherwise `y_J` lies in `I_J`, whose right end is
`3^{k} 2^{-s} (X + 2^h) = 2^{L_J - h} (X + 2^h) <= 2^B (1 + X/2^h)` (`k` the number of Syracuse
steps made, `s` the sum of their valuations). Hence under the true
law

    P( Syr^{k}(N) < 2^B (1 + X/2^h) for some k )  >=  1 - 2 C_3 B^{-A}.

The window has `2^{h-1}` odd integers. ∎

## Consequences

**Corollary 23 (the map `T`, windows).** Let `T(n) = n/2` for even `n` and `(3n + 1)/2` for
odd `n`, as in `notes/first-passage.md`. For every `A` there is `C_A` such that for all
`h >= 1`, `H = 2^h`, all integers `X >= H` and all real `Z >= 2`

    #{ n in [X, X + H) : T^s(n) >= (X/H) Z for all s >= 0 }  <=  C_A (log Z)^{-A} H.

*Proof.* If `Z >= 2H` there is nothing to prove, since `n < X + H <= 2X <= (X/H) Z`. Let
`Z < 2H` and `B = log2(Z/3)`, so `B <= h`; if `B < 1` the bound holds with `C_A = (log 6)^A`.
Write `n = 2^v m` with `m` odd; the orbit of `n` under `T` contains `m` and all `Syr^k(m)`.
For a fixed `v < h` the odd `m` with `2^v m` in the window lie in an interval of length
`2^{h-v}` starting at `X/2^v`, which is covered by the window `[X_v, X_v + 2^{h-v})`,
`X_v = floor(X/2^v)`, and one more integer. Theorem 22 for that window has the threshold
`2^B (1 + X_v/2^{h-v}) <= 2^B (1 + X/H) <= 2^{B+1} X/H < (X/H) Z`, and bounds the number of
exceptional `m` by `C_A B^{-A} 2^{h-v} + 1`. Summing over `v < h` gives at most
`2 C_A B^{-A} H + h` exceptional `n`, and there is at most one `n` in the window with
`v >= h`. Since `B <= h`, `h + 1 <= C'_A B^{-A} 2^h`. Finally `B = log2(Z/3) >= 0.38 log2 Z` for
`Z >= 6`, which turns `B^{-A}` into `C (log Z)^{-A}`. ∎

This improves the threshold of Corollary 13 of `notes/first-passage.md`, not its rate: all
but `o(H)` of the integers of a window have an iterate below `(X/H) Z(H)` for *any* function
`Z` that tends to infinity, where that corollary needs `Z >= (log H)^p`, `p > 9.9911...`. For large
`Z` the older bound `C h^{1/2} (log hZ)^{3/2} Z^{-c} H` is much the smaller of the two (a power
of `Z` against a power of `log Z`), and it has explicit constants.

**Corollary 24 (natural density).** For every `A` there is `C_A` such that for all `x >= 2`
and `Z >= 2`

    #{ n <= x : T^s(n) >= Z for all s >= 0 }  <=  C_A x (log Z)^{-A}.

In particular, for every function `f` with `f(n) -> infinity`, the set of `n` whose orbit
goes below `f(n)` has natural density 1.

*Proof.* For `Z < 4` the bound holds with `C_A = 2^A`. Let `Z >= 4` and `B = log2 Z - 1`, so
`B >= (log2 Z)/2`. For `i >= 1`, Theorem 22 with `X = 2^i`, `h = i` says that at most
`C_A B^{-A} 2^i` of the odd `m` in `[2^i, 2^{i+1})` have no Syracuse iterate below
`2^{B+1} = Z`; and `m = 1` is below `Z`. An `n <= x` without an iterate below `Z` is
`2^v m` with such an `m`; for each `v` these number at most
`sum_{i : 2^{i+v} <= x} C_A B^{-A} 2^i <= 2 C_A B^{-A} x/2^v`, and the sum over `v` is at most
`4 C_A B^{-A} x`. For the last statement put `f~(x) = inf_{n >= x} f(n)`, which tends to
infinity; the `n` in `(x/2, x]` whose orbit does not go below `f(n)` do not go below
`f~(x/2)`, and their number is `o(x)`; sum over the dyadic ranges. ∎

Given Theorem 20, this is the theorem of Tao's paper with natural density in place of
logarithmic density, and with the rate `(log Z)^{-A}` for every `A` in place of
`(log Z)^{-c}` for one `c > 0` (his Theorem 3.1).

**Corollary 25 (the funnel).** In the setting of Theorem 22 with `B < h`, all but
`C_A B^{-A} 2^h` of the odd integers of the window have an iterate in a set of at most
`C_A ( sqrt(h log h) + B ) B 2^B` integers that depends only on `X`, `h`, `B` and `A`.

*Proof.* By the comparison in the proof of Theorem 22, with probability at least
`1 - C B^{-A}` the history does not fail and `y_J` is an odd integer of `I_J`. The interval
`I_J = 3^{k} 2^{-s} I_0` is determined by the total number `k` of Syracuse steps and the
total `s` of the valuations. `L_J = h - k (2 - log2 3) - (s - 2k)` lies in `(0.75 B, B]`,
and `|s - 2k|` is at most the sum of the `lambda_j`, which is at most
`C sqrt(A h log h)` because the `L_j` decrease geometrically. So `k` takes at most
`C ( sqrt(A h log h) + B )` values, for each of them `s` takes at most `B` values, and each
interval has at most `2^B` odd integers. ∎

Corollary 13 of `notes/first-passage.md` had `(log H)^{p + 1/2} (loglog H)^{1/2}` integers at
height `(X/H)(log H)^p`, `p > 9.9911...`. Here the height is `(X/H) 2^{B+1}` and the number is
`sqrt(h log h)` times a function of `B` alone. A factor `sqrt(h)` cannot be avoided in a
count by the pair (number of Syracuse steps, sum of the valuations): that pair takes about
`sqrt(h)` values.

## The number of steps

The model of Theorem 22 also gives the law of the *number* of Syracuse steps that the descent
takes. One addition to the proof of Theorem 22 is needed.

**Addendum to Theorem 22 (a stage may also fail on its valuations).** Let the true process
of the proof fail at stage `j + 1` also when the tuple of the `n` valuations of that stage
lies in a set `F`, which may depend on the history, with `P( Geom(2)^n in F ) <= L_j^{-A}`.
The model is not changed. Then the comparison still holds: `e_J <= C_4 B^{-A}`.

*Proof.* Apply the stage with and without the extra rule to the model law of index `j`.
The two results differ only by the mass of the histories with `t_{j+1}` in `S` and
valuations in `F`, which is moved to the failed state. By step (i) of the proof of
Lemma 21, summed over `r`, a tuple `a` with `|a| <= beta` has probability at most
`(1 + 3/K) 2^{-|a|}` under `mu(I_j, nu_j)`; so that mass is at most `2 L_j^{-A}`, and the two
results are at distance at most `4 L_j^{-A}`. The error of a stage grows from `17 L_j^{-A}`
to at most `21 L_j^{-A}`. ∎

Put `delta = 2 - log2 3 = 0.41504...` and let `Phi` be the standard normal distribution
function.

**Corollary 26 (the number of Syracuse steps down to the floor).** For an odd `N` in
`[X, X + 2^h)` and `B >= 1` let `kappa_B(N)` be the least `k >= 0` with
`Syr^k(N) < 2^B (1 + X/2^h)`. Let `h -> infinity` and `B = B(h) -> infinity` with
`B = o(sqrt(h))`. Then, uniformly in the integer `X >= 0` and in the real `w`,

    2^{1-h}  #{ N odd in [X, X + 2^h) :  kappa_B(N) <= h/delta + w sqrt(2h/delta^3) }   ->   Phi(w).

In words: in every window the number of Syracuse steps needed to come down by the length of
the window, up to the slowly growing factor `2^B`, is asymptotically normal, with mean
`2.409 h` and standard deviation `5.289 sqrt(h)`.

*Proof.* Use the proof of Theorem 22 with `A = 1`; `h` is so large that `L_* <= B < h`. For
a history write `k_j` for the number of Syracuse steps and `s_j` for the sum of the
valuations up to the end of stage `j`, and `W_j = s_j - 2 k_j`. Then
`L_j = h + k_j log2 3 - s_j = h - delta k_j - W_j`.

*(a) The model.* In the model, `t_{j+1} - 2 n_{j+1}` has, given a history that has not
stopped, the characteristic function `phi(theta)^{n_{j+1}}` with

    phi(theta) = E e^{i theta (a - 2)} = e^{-i theta}/(2 - e^{i theta}) = exp( -theta^2 + O(|theta|^3) )

(`a` geometric; its variance is 2). Let the model history stop at the first stage `J*` at
which it fails or reaches `L <= B`, and let `W*`, `k*` be the values there (for a failed
history, including the stage at which it failed). `Y_j = exp(i theta W_j) phi(theta)^{-k_j}`
is a martingale and the number of stages is bounded, so `E Y_{J*} = 1`. Take
`theta = s / sqrt(2h/delta)` with `s` fixed. On a history that has not failed,
`|W*| <= sum_j lambda_j <= C sqrt(h log h)` and `0 < L_{J*} <= B`, so
`k* = (h - L_{J*} - W*)/delta = h/delta + O(sqrt(h log h) + B)` and
`phi(theta)^{-k*} = e^{s^2/2} (1 + o(1))` uniformly. On a failed history `k* <= 4h` (each
stage has `n <= L_j/2` and the `L_j` decrease by the factor 0.85) and
`|phi(theta)|^{-k*} = (5 - 4 cos theta)^{k*/2} <= e^{theta^2 k*} <= e^{2 s^2}`, and failure has
probability at most `C/B`. Hence `E exp(i theta W*) -> e^{-s^2/2}`: in the model,
`W*/sqrt(2h/delta)` converges in law to the standard normal law. The law of the history in
the model does not depend on `X`.

*(b) No early passage.* Let stage `j + 1` of the true process fail in addition when
`L_j > 4B` and its valuations `a` have `a_[1,k] - 2k > 0.29 L_j` for some `k <= n`. By T2 the
probability of this for `Geom(2)^n`, `n <= L_j/2`, is at most `C L_j e^{-c L_j} <= L_j^{-1}`
(for this `L_*` is enlarged once more, by an amount that depends on the constants of T2
only), so the addendum applies. The `N < 2^{-B}(X + 2^h)` are a proportion at most `2^{2-B}` of the
odd integers of the window; leave them out. For the others and a history that has not
failed, `y_j = Syr^{k_j}(N) >= 3^{k_j} 2^{-s_j} N = 2^{L_j - h} N >= 2^{L_j - B}(1 + X/2^h)`, and
for `k <= n` steps into a stage that starts at `L_j > 4B`,

    Syr^k(y_j) >= 3^k 2^{-a_[1,k]} y_j >= 2^{L_j - B - delta k - (a_[1,k] - 2k)} (1 + X/2^h) >= 2^B (1 + X/2^h),

because `delta k <= 0.21 L_j`, `a_[1,k] - 2k <= 0.29 L_j` and `B < L_j/4`. So no iterate up to
the first stage boundary `j_1` with `L_{j_1} <= 4B` is below the threshold. From there to the
end there are at most `sum_{j >= j_1} L_j/2 <= 14 B` steps. If moreover `y_J` lies in `I_J`,
it is below the threshold. Hence `k_J - 14 B <= kappa_B(N) <= k_J`.

*(c) Conclusion.* By the comparison (with the addendum), the true law of
`(history, y_J)` is within `C/B` of the model's; in the model the history fails with
probability at most `C/B`, and otherwise `y_J` lies in `I_J`. With
`k_J = (h - L_J - W_J)/delta` and (b),

    ( kappa_B(N) - h/delta ) / sqrt(2h/delta^3) = - W_J / sqrt(2h/delta) + O( B/sqrt(h) )

outside a set of proportion `o(1)`, and by (a) the right side converges in law to the
standard normal law. The convergence is uniform in `w` because `Phi` is continuous, and
uniform in `X` because no bound depends on `X`. ∎

**Corollary 27 (the count of odd steps to 1).** Let `r(N)` be the number of Syracuse steps
before the orbit of the odd number `N` first visits 1 (infinite if it never does). As
`h -> infinity`, uniformly in `w`,

    2^{1-h}  #{ N odd in [2^h, 2^{h+1}) :  r(N) <= h/delta + w sqrt(2h/delta^3) }   <=   Phi(w) + o(1).

If every positive integer reaches 1, equality holds: `r` is then asymptotically normal on
dyadic blocks, with mean `h/delta` and variance `2h/delta^3`.

*Proof.* With `X = 2^h` the threshold of Corollary 26 is `2^{B+1} > 1`, so
`r(N) >= kappa_B(N)`; take `B = floor(h^{1/4})`. For the second statement let `g(b)` be the
largest `r(y)` over the odd `y < 2^{b+1}`, finite by assumption, and let `B(h)` be the
largest integer `b <= h^{1/4}` with `g(b) <= h^{1/4}`. Then `B(h) -> infinity`, and
`kappa_B(N) <= r(N) <= kappa_B(N) + h^{1/4}` whenever `kappa_B(N)` is finite. ∎

`r` is the count of the handoff, and `C_R(D)/|D|` its distribution function on a window `D`.
The first statement is an unconditional upper bound for the hit fraction of a dyadic block
at every budget `R`: at most `Phi( (R - h/delta)/sqrt(2h/delta^3) ) + o(1)`. (It holds for
all integers of the block, not only the odd ones: `r(2^v m) = r(m)`, and the exponent `v`
is bounded in probability.) The maximum of the normal density with this variance is
`0.0754/sqrt(h) = 0.107/sqrt(i)` at half-level `i = 2h`, which agrees with the peak of the
density of `r` in `notes/findings.md` (§4.1; the table of §3.3 gives 0.102 to 0.104). The corollary does not give that local statement:
it is about the distribution function, and its error term `o(1)` is not quantified.

I do not know whether the conditional statement is in the literature. The normal law for
the total stopping time is the standard prediction of the stochastic models of the `3x + 1`
map; what is proved here is that it follows from the conjecture itself, and that one half
of it, the upper bound for the distribution function, holds without it.

**Measured** (`src/steps_clt.py`, random odd starts, `B = 20`; `r` standardised with the
mean and variance above):

| bits | samples | mean of standardised `r` | its standard deviation | largest difference from `Phi` | sampling error |
|---|---|---|---|---|---|
| 100 | 20000 | +0.050 | 0.991 | 0.026 | 0.010 |
| 400 | 8000 | +0.024 | 1.001 | 0.013 | 0.015 |
| 1600 | 3000 | +0.006 | 0.986 | 0.017 | 0.025 |

`r - kappa_20` has mean 48.6 at all three sizes, close to `21/delta = 50.6`, the steps that
the last 21 binary digits take at the mean rate. For windows far above their length the
same script gives, for `kappa_20 + 20/delta` (the corollary does not need the shift; at
these sizes `B/sqrt(h)` is not small) on a window of `2^400` integers at a random 2000-bit
`X`: standardised mean +0.04, standard deviation 0.99, largest difference from `Phi` 0.023;
and on the window of `2^400` integers ending at `2^2000`: +0.04, 0.97, 0.023 (4000 samples
each, sampling error 0.022).

## Prescribed blocks

In the proof of Theorem 22 each stage is as long as the interval allows, so the number of
steps of a stage depends on the history. The proof does not need this. It also gives a
statement about blocks of lengths fixed in advance, and with it the law of the sum of the
valuations far beyond the range `n < h/2`, in which the valuations are independent for the
trivial reason that the window contains every residue modulo `2^h` once.

**Theorem 28 (sums over prescribed blocks).** For every `A >= 1` there are constants `C_A`
and `L_*` with the following property. Let `h >= 1`, `X >= 0`, `B >= L_*`, and let
`n_1, ..., n_J` be positive integers. Put `ell_{-1} = 0`, `ell_0 = h` and, for `j >= 1`,

    lambda_j = ceil( C_A ( sqrt(n_j log ell_{j-1}) + log ell_{j-1} ) ),      ell_j = ell_{j-1} - delta n_j - lambda_j.

Suppose that for `j = 1, ..., J`

    ell_{j-1} >= B,     n_j >= ell_{j-1}^{1/4} + 1,     n_j >= lambda_j,
    2 n_j + lambda_j <= ell_{j-1} - 4 ell_{j-2}^{1/4} - (A + 1) log2 ell_{j-1} - 2.

For `N` uniform among the odd integers of `[X, X + 2^h)` let `t_j` be the sum of the
valuations of the Syracuse steps number `n_1 + ... + n_{j-1} + 1` to `n_1 + ... + n_j` of
`N`. Then

    || law of (t_1, ..., t_J)  -  p_{n_1} x ... x p_{n_J} ||  <=  C_A B^{-A}.

*Proof.* Run the proof of Theorem 22 with `A + 1` in place of `A` and with the following
stage rule. Besides `(L, M, Theta)` the state carries the number `ell = ell_j`. It is a lower
bound for `L_j` on every history that has not failed, because
`L_j = L_{j-1} + n_j log2 3 - t_j >= L_{j-1} - delta n_j - lambda_j` when
`|t_j - 2 n_j| <= lambda_j`. Stage `j + 1` uses the prescribed `n = n_{j+1}` and

    M' = ceil( ell^{1/4} ),    beta = floor( ell - M log2 3 - (A+1) log2 ell ) - 1,    lambda = lambda_{j+1},    S = { t : |t - 2n| <= lambda }.

Here `M = ceil(ell_{j-1}^{1/4})` is the level left by the stage before (`M = 0` at the
start), so `M log2 3 <= 4 ell_{j-1}^{1/4}`, and the hypotheses give `M' <= n`, `n >= lambda`
and `2n + lambda <= beta`; hence `S` lies in `[n, beta]`. Further
`K = 2^{L}/(2^{beta+1} 3^M) >= 2^{ell}/(2^{beta+1} 3^M) >= ell^{A+1}`, and
`P(|Geom(2)^n| not in S) <= ell^{-A-1}` by T2 if `C_A` is large. From `2n + lambda <= ell`
and `lambda <= n` we get `ell_{j+1} >= ell - (1 + delta) n >= 0.29 ell`. The tilt bound left
by the stage is at most `1/p_n(t) <= ell^{C_2}` for `t` in `S`, by the computation in the
proof of Theorem 22: it uses `(lambda + 1)^2/(n - 1) <= C log ell`, which holds because
`n >= ell^{1/4} + 1`. In terms of the next state this is at most `(ell_{j+1}/0.29)^{C_2}`. So
Lemma 21 and Theorem 20 give, as before, the error `17 ell_j^{-A-1}` for stage `j + 1`, and
`e_J <= 17 sum_{j=1}^{J} ell_{j-1}^{-A-1}`.

In the model `t_{j+1}` has the law `p_{n_{j+1}}` whatever the history is, because `n_{j+1}`
does not depend on it. So the model law of a history that has not failed is the product
law restricted to the product of the sets `S`, and the model fails with probability at most
`sum_j ell_{j-1}^{-A-1}`. Therefore

    || law of (t_1, ..., t_J) - product ||  <=  2 e_J + 2 sum_j ell_{j-1}^{-A-1}  <=  36 sum_j ell_{j-1}^{-A-1}.

The stages with `ell_{j-1}` in `[2^i B, 2^{i+1} B)` number at most `C (2^i B)^{3/4} + 1`, since
each lowers `ell` by at least `delta ell^{1/4}`; they contribute at most `C (2^i B)^{-A - 1/4}`.
The sum over `i >= 0` is at most `C B^{-A}`. ∎

**Corollary 29 (the sum of the valuations).** For every `A >= 1` there is `C_A` such that
for all `h >= 2`, `X >= 0`, all `B >= 1` and every

    1 <= n  <=  ( h - B - C_A sqrt(h log h) ) / delta,

the sum `s_n(N) = |a^(n)(N)|` of the first `n` valuations of a uniform odd `N` in
`[X, X + 2^h)` satisfies `|| law of s_n(N) - p_n || <= C_A B^{-A}`. In particular there is an
absolute constant `C` with

    P( s_n(N) = s )  <=  C / sqrt(n)      for all s and all  n <= ( h - C sqrt(h log h) ) / delta,

so two independent odd members of the window have the same sum of valuations after `n`
Syracuse steps with probability at most `C/sqrt(n)`.

*Proof.* The range of `n` is empty unless `B < h`. We may assume `B >= L_*`, since otherwise
the bound exceeds 2 for a suitable `C_A`.

If `n <= h/4`, count residues: a tuple `a` of `n` valuations with `|a| < h` belongs to
exactly `2^{h-1-|a|}` odd integers of the window (one residue class modulo `2^{|a|+1}`), so
the distance is at most `2 P(|Geom(2)^n| >= h) <= C e^{-ch} <= C_A B^{-A}`.

Let `n > h/4`. Call a block length *admissible* at a state if it satisfies the last three
conditions of Theorem 28 there. The last condition is monotone: it holds for all lengths up
to a largest one, `n^max = ell/2 - O_A(sqrt(ell log ell))`. The other two hold for all
lengths between `n^min(ell) = ceil(ell^{1/4}) + 1` and `n^max` once `ell >= L_*`. Take blocks
of the largest admissible length one after the other, as long as the lengths taken add up
to less than `n`. Then `ell_j <= 0.85 ell_{j-1}`, so the `lambda_j` taken add up to at most
`C'_A sqrt(h log h)`, and the current state has

    ell = h - delta (sum of the lengths) - (sum of the lambda_j) > h - delta n - C'_A sqrt(h log h) >= B

if the `C_A` of the corollary is at least `C'_A + 2 C''_A`, where `C''_A sqrt(h log h)` bounds
a single `lambda_j`. So the construction does not stop early. Let `J` be the first index at
which the lengths add up to at least `n`, and let `r >= 1` be what the first `J - 1` blocks
leave of `n`; `r` is at most the largest admissible length. If `r >= n^min(ell_{J-1})`, take
`n_J = r`. If not, then `J >= 2`, because `n > h/4` exceeds `n^min(h)`; shorten block `J - 1`
by `d = n^min(ell_{J-2})` and take `n_J = r + d`. The shortened block is still admissible
(`n^max - d >= n^min`). It leaves an `ell_{J-1}` between its old value and `ell_{J-2}`, so
`n_J >= d >= n^min(ell_{J-1})`; and `n_J < 2d` is far below the largest admissible length at
`ell_{J-1} >= 0.29 ell_{J-2}`.

In both cases the lengths add up to `n`, the `lambda_j` add up to at most
`(C'_A + 2 C''_A) sqrt(h log h)`, and so

    ell_J = h - delta n - sum_j lambda_j >= B;

the earlier `ell_{j-1}` are larger. So Theorem 28 applies, and the sum of independent
variables with the laws `p_{n_j}` has the law `p_n`.

For the second statement take `A = 1` and `B = sqrt(h)`, and use `p_n(s) <= C/sqrt(n)` (T2)
and `n <= 2.41 h`. ∎

Corollary 29 says that the *sum* of the valuations keeps its law for about `2.41 h` steps,
almost five times the trivial range, until the orbit is within `C sqrt(h log h)` binary
digits of the floor of the window. The tuple itself cannot keep its law that long: there
are only `2^{h-1}` starts. The last statement is of the handoff's kind, a bound for pairs,
in the direction opposite to the pair estimate: the handoff bounds the probability that
two neighbours have *not* met; this bounds the probability that two members of a window
have been multiplied by the same factor `3^n 2^{-s}`.

At sizes that can be enumerated the range of the corollary is empty or nearly so
(`sqrt(h log h)` is not small against `h`). `src/stages.c` with a single block shows the
shape. For the `2^26` integers after a random 56-bit `X` (`h/delta = 63`) the distance
between the law of `s_n` and `p_n` is 0.0002, 0.006, 0.055, 0.11, 0.29, 0.45 for
`n = 8, 16, 24, 32, 40, 48`. For `2^32` integers after a random 60-bit `X` (`h/delta = 77`)
it is 0.0006, 0.0025, 0.0077 for `n = 16, 20, 24`, against 0.006 at `n = 16` and 0.055 at
`n = 24` for `2^26`.

## Invariant sets

A set `G` of odd positive integers is *invariant* if `N` is in `G` exactly when `Syr(N)` is,
for every odd `N >= 1`. The set of the odd `N` whose orbit reaches 1 is invariant; so is its
complement, and so is every union of trees of the Syracuse graph. For a real interval `J`
let `d_G(J)` be the proportion of the odd integers of `J` that lie in `G` (zero if `J`
contains no odd integer).

Theorem 22 follows an orbit down and uses the mixing at each stage. For an invariant set one
stage is enough, because the last `M'` steps of a stage can be undone.

**Proposition 30 (a stage forgets all but its last `M'` steps).** In the setting of
Lemma 21 put `m = n - M'`. Let `P_1` be the law of `Syr^n(y)` for `y` with the law
`mu(I, nu)`. Let `P_2` be the law of `Syr^{M'}(y'')`, where `c` is `Geom(2)^m` and, given
`c`, `y''` is uniform on the odd integers of `3^m 2^{-|c|} I`. Then for every set `E` of odd
integers

    | P_1(E) - P_2(E) |  <=  q + 68/K + 2 Theta sum_{t in S} Osc_{M', n+M}(gamma_t),      q = P( |Geom(2)^n| not in S ).

(For the `c` for which `3^m 2^{-|c|} I` contains no odd integer, `y''` is left undefined and
these `c` count for nothing in `P_2(E)`.) Consequently, if `G` is invariant,

    | mu(I, nu)(G)  -  E_c d_G( 3^m 2^{-|c|} I ) |  <=  q + 68/K + 2 Theta sum_{t in S} Osc_{M', n+M}(gamma_t).

*Proof.* Write `Err = 16/K + Theta sum_{t in S} Osc_{M', n+M}(gamma_t)` and let `Q` be the
measure `sum_{t in S} p_n(t) mu(I'_t, nu'_t)` on the odd integers; its mass is `1 - q`.

*The first system.* Split `P_1 = P_1^S + P_1^rest` according to whether the sum `t` of the
`n` valuations of `y` is in `S`. By Lemma 21, `||P_1^S - Q|| <= Err` and the mass of
`P_1^rest` is at most `q + Err`.

*The second system.* Fix `c` with `|c| <= beta - M'` and apply Lemma 21 to the interval
`I''_c = 3^m 2^{-|c|} I` with the trivial law (level 0), with `M'` Syracuse steps, new level
`M'`, the bound `beta - |c|` in place of `beta` and the set `S''_c = { t'' >= M' : |c| + t''
in S }`, which lies in `[M', beta - |c|]`. The number `K` of this application is
`3^m 2^{-|c|} l / 2^{beta - |c| + 1} = 3^{m+M} K >= K`, and its oscillation term vanishes,
because the old level is 0 and the new level equals the number of steps. The image interval
is `3^{M'} 2^{-t''} I''_c = I'_t` with `t = |c| + t''`. So

    sum_{t'' in S''_c} sum_z | P( t'', Syr^{M'}(y'') = z | c ) - p_{M'}(t'') mu(I'_{|c|+t''}, nu''_{t''})(z) |  <=  16/K,

where `nu''_{t''}` is the law of `F_{M'}(b) mod 3^{M'}` for `b = Geom(2)^{M'}` conditioned on
`|b| = t''` (the tilt `p_0(t'' - s)/p_{M'}(t'')`). Let `P_2^S` be the part of `P_2` with
`|c| + t''` in `S` (it involves only `c` with `|c| <= beta - M'`) and `P_2^rest` the rest.
Summing over `c` with the weights `2^{-|c|}`,

    || P_2^S - R ||  <=  16/K,       R = sum_{t in S} sum_{t''} p_m(t - t'') p_{M'}(t'') mu(I'_t, nu''_{t''}).

*`R` and `Q`.* By step (vii) of Lemma 21, `nu'_t` is the law of `F_{M'}` of the last `M'`
entries of a tuple `a = Geom(2)^n` conditioned on `|a| = t`. The sum of these entries is
`t''` with probability `w_t(t'') = p_m(t - t'') p_{M'}(t'')/p_n(t)`, and given that sum they
have the law of `b` above. So `nu'_t = sum_{t''} w_t(t'') nu''_{t''}`. For a probability
law `nu*` on `Z/3^{M'}`, `mu(I'_t, nu*)(z) = nu*(z mod 3^{M'})/Z(nu*)`, where the normalising
sum `Z(nu*)` lies between `K' - 1` and `K' + 1`, `K' = 3^{m+M} K_t >= K`: each residue modulo
`3^{M'}` has between `K' - 1` and `K' + 1` odd members in `I'_t`, whose length is
`2 * 3^{M'} K'`, and `nu*` is a probability law. Hence
`mu(I'_t, nu*)` is within `1/K'` of the measure `nu*(z mod 3^{M'})/K'`, which is linear in
`nu*`, and therefore `|| mu(I'_t, nu'_t) - sum_{t''} w_t(t'') mu(I'_t, nu''_{t''}) || <= 2/K`.
Summing over `t` in `S` with the weights `p_n(t)`: `||Q - R|| <= 2/K`.

*Together.* `||P_2^S - Q|| <= 18/K`, so the mass of `P_2^rest` is at most `q + 18/K`. For a
set `E`,

    | P_1(E) - P_2(E) |  <=  ||P_1^S - Q|| + ||Q - P_2^S|| + max( mass of P_1^rest, mass of P_2^rest )
                         <=  Err + 18/K + q + Err + 18/K.

If `G` is invariant, `Syr^n(y)` is in `G` exactly when `y` is, so `P_1(G) = mu(I, nu)(G)`;
and `Syr^{M'}(y'')` is in `G` exactly when `y''` is, so `P_2(G) = E_c d_G(I''_c)`. ∎

**Corollary 31 (invariant sets are harmonic).** For every `A` there are `C_A` and `L_*`
such that for every invariant set `G`, every real `u >= 0` and every `L >= L_*`, with
`I = [u, u + 2^L)`,

    | d_G(I)  -  sum_{a >= 1} 2^{-a} d_G( 3 * 2^{-a} I ) |  <=  C_A L^{-A}.

*Proof.* Proposition 30 with the trivial law (`M = 0`, `Theta = 1`), `m = 1`,
`M' = ceil(L^{1/8})`, `n = M' + 1`, `lambda = ceil( C_1 ( sqrt(A n log L) + A log L ) )`,
`S = { t : |t - 2n| <= lambda }` and `beta = 2n + lambda`. For large `L`: `lambda <= n`, so
`S` lies in `[n, beta]`; `K = 2^{L - beta - 1} >= 2^{L/2}`; `q <= L^{-A}` by T2; and by
Theorem 20 with `A' = 8 (A + 1)` the last term is at most
`2 (2 lambda + 1) C_{A'} L^{-A-1} <= L^{-A}`. ∎

For an invariant set, `d_G(I)` is, up to boundary terms, the mean over the first valuation
`a` of the density of `G` in one residue class modulo 3 of the interval `3 * 2^{-a} I`
(shifted by `2^{-a}`): the image of the `N` with that valuation. The corollary says that
the residue class may be dropped. For a set that is not invariant the relation of the
corollary fails in general (for example for the integers with an even number of binary
digits).

Let `f(L) = d_G( 2^L I_0 )` for a fixed interval `I_0 = [xi, xi + 1)`, `xi >= 0`. The corollary
says `|f(L) - E f(L + log2 3 - a)| <= C_A L^{-A}` for a geometric `a`: the density of an
invariant set, as a function of the logarithm of the scale, is harmonic up to a summable
error for the random walk with steps `log2 3 - a`. This walk has drift `-delta` and its
steps are not contained in a lattice, because `log2 3` is irrational. The renewal theorem
then gives a limit.

**Theorem 32 (invariant sets have a natural density).** Every invariant set `G` has a
natural density among the odd integers: `#(G ∩ [1, x]) / (x/2)` converges as `x -> infinity`.
More precisely, with `f(L) = d_G([0, 2^L))` and for every `A >= 2`,

    | lim f  -  int_0^infinity f(B - x) pi(dx) |  <=  C_A B^{1-A}       for all B >= L_*,

where `L_* = L_*(A)` is that of Corollary 31, `pi` is the probability law on `[0, infinity)` with density `P(H > x)/E H`, and `H` is
the first positive value of the walk `U_k = sum_{i <= k} (a_i - log2 3)`. So the density of an
invariant set is determined, up to `C_A B^{1-A}`, by the set below `2^B`, with constants that
do not depend on the set.

*Proof.* Let `Lambda_0 = L` and `Lambda_{k+1} = Lambda_k + log2 3 - a_{k+1}` with independent
geometric `a_k`, and for `B >= L_*`, `L >= B`, let `tau` be the first `k` with
`Lambda_k < B`. The walk has drift `-delta` and steps with exponential tails, so
`E tau < infinity`, and the expected number of `k` with `Lambda_k` in a given interval of
length 1 is at most an absolute constant `C_0` (after the first visit, the further visits
are among the `k` with `|U_k| <= 1` for a copy of the walk `U` below started at 0, and a
walk with drift makes finitely many such visits in the mean). By Corollary 31 (with `xi = 0`), each step
before `tau` changes the conditional mean of `f(Lambda_k)` by at most `C_A Lambda_k^{-A}`.
Summing,

    | f(L) - E f(Lambda_tau) |  <=  C_A E sum_{k < tau} Lambda_k^{-A}  <=  C_A C_0 sum_{j >= floor(B)} j^{-A}  <=  C'_A B^{1-A}.

`B - Lambda_tau` is the amount by which the walk `U_k = L - Lambda_k` exceeds `L - B` when it
first does. The first time `U` exceeds a level is a ladder epoch, so this amount is the
residual waiting time at `L - B` of the renewal process whose steps are independent copies
of `H`. `E H` is finite, and `H` is not concentrated on a lattice `d Z`: it takes the values
`2 - log2 3` (`a_1 = 2`) and `3 - log2 3` (`a_1 = 3`), so `d` would have to divide their
difference 1, and then `2 - log2 3` would be rational. By the renewal theorem (in the form:
the residual waiting time of a renewal process with non-lattice steps of finite mean
converges in law to the law with density `P(H > x)/E H`) the residual waiting time converges
in law, as `L - B -> infinity`, to `pi`. The function `x -> f(B - x)` is bounded and has
countably many discontinuities, and `pi` has a density; so
`E f(Lambda_tau) -> int f(B - x) pi(dx)` as `L -> infinity`. Hence

    limsup_{L -> infinity} f(L) - liminf_{L -> infinity} f(L)  <=  2 C'_A B^{1-A}

for every `B`, and `f` converges. `L` runs over the reals, so this is the convergence of
`#(G ∩ [1, x])/(x/2)`. The displayed bound for the limit is the same computation. ∎

Remarks.

* For a set `E` of positive integers with `n` in `E` exactly when `T(n)` is, the odd members
  form an invariant set `G`, and `2^v m` is in `E` exactly when `m` is; so `E` has the
  natural density of `G` among the odd integers.
* The limit is the same along every window `[X, X + H)` with `X/H` bounded: that follows
  from the existence of the density. For windows with `X/H -> infinity` the proposition and
  the corollary still hold, uniformly, but the walk then ends at intervals of bounded
  length far above their length, and nothing forces the density there to be close to the
  global one.
* *Sets invariant above a threshold.* Suppose only that, for the odd `N > N_0`, `N` is in
  `G` exactly when `Syr(N)` is. Then the second inequality of Proposition 30 holds with the
  additional term `4 N_0/K` on the right. In the proof, `y` is in `G` exactly when
  `Syr^n(y)` is, provided that `y, ..., Syr^{n-1}(y)` are all above `N_0`. When the sum `t`
  of the valuations is in `S`, each of these iterates is at least `2^{-t} y >= 2^{-beta} y`,
  and `y <= 2^beta N_0` has probability at most `2 N_0/K` under `mu(I, nu)`. So
  `P(y in G, t in S)` is within `2 N_0/K` of `P_1^S(G)`. In the same way
  `P(y'' in G, |c| + t'' in S)` is within `2 N_0/K` of `P_2^S(G)`. The parts with the sum
  outside `S` are treated as before. Corollary 31 then holds with the error
  `C_A L^{-A} + 4 N_0 2^{-L/2}`, and Theorem 32 holds for such sets, with the additional
  term `C N_0 2^{-B/2}` in the displayed bound. This covers the set of the `N` whose orbit
  passes through a given number `a` (it is invariant above `N_0 = a`): it has a natural
  density. Theorem 38 and Corollary 39 below hold for such sets as well, with the same additional
  terms.
* The existence of the density for invariant sets is stated in the 2026 literature
  (Petojević and Tamura, arXiv:2611.39424, Remark 12.31, attribute it to a preprint of Leen
  that I could not read). The proof here is by a different route, through Theorem 20 and
  the renewal theorem, and it gives the bound with constants independent of the set.

**Corollary 33 (membership and the number of steps are independent in the limit).** Let `G`
be invariant with natural density `d(G)` among the odd integers, and fix `xi_0`. In the
setting of Corollary 26, uniformly in `w` and in the integers `0 <= X <= xi_0 2^h`,

    2^{1-h}  #{ N odd in [X, X + 2^h) :  N in G,  kappa_B(N) <= h/delta + w sqrt(2h/delta^3) }   ->   d(G) Phi(w).

*Proof.* Use the proof of Corollary 26, with `h` so large that `0.75 B >= L_*`. `N` is in
`G` exactly when `y_J` is. By Proposition 30, applied to the final state
`(L_J, M_J, Theta_J)` of a history with the parameters that the stage rule gives for a
state with these values (they are admissible because `L_J > 0.75 B >= L_*`), the model
probability that `y_J` is in `G`, given the history, is

    mu(I_J, nu_J)(G)  =  E_c d_G( 3^m 2^{-|c|} I_J )  +  O( L_J^{-1} ),

where `m >= 1` and all but a proportion `L_J^{-1}` of the `c` give an interval of length at
least `2^{L_J/2}`. These intervals are `[u, u + l)` with `u/l = X/2^h <= xi_0`, so by
Theorem 32 their `d_G` is within `eta(B)` of `d(G)`, with `eta(B) -> 0` as `B -> infinity`
(`L_J > 0.75 B`). So `mu(I_J, nu_J)(G) = d(G) + o(1)` uniformly over the histories that have
not failed. The event in the statement lies between `{ y_J in G, k_J <= R }` and
`{ y_J in G, k_J <= R + 14 B }` up to a proportion `o(1)`, with
`R = h/delta + w sqrt(2h/delta^3)`; by the comparison the true probability of
`{ y_J in G, k_J <= R }` is within `o(1)` of the model mean of
`1[k_J <= R] mu(I_J, nu_J)(G)`, which is `(d(G) + o(1))` times the model probability of
`k_J <= R`; and that tends to `Phi(w)` by part (a) of the proof of Corollary 26. ∎

**Corollary 34 (the hit counts of the handoff on dyadic blocks).** Let `d_1` be the natural
density, among the odd integers, of the set of the odd `N` whose orbit reaches 1; it exists
by Theorem 32. Then, uniformly in `w`,

    2^{1-h}  #{ N odd in [2^h, 2^{h+1}) :  r(N) <= h/delta + w sqrt(2h/delta^3) }   ->   d_1 Phi(w).

*Proof.* Let `G` be that set and `g(b)` the largest `r(y)` over the odd `y < 2^{b+1}` in `G`,
which is finite. Choose `B(h) -> infinity` with `B <= h^{1/4}` and `g(B) <= h^{1/4}`. If `N` is
in `G`, then `kappa_B(N) <= r(N) <= kappa_B(N) + h^{1/4}`; if not, `r(N)` is infinite. Apply
Corollary 33 with `X = 2^h`. ∎

This replaces Corollary 27: the hit fraction of a dyadic block at budget `R` is
`d_1 Phi( (R - h/delta)/sqrt(2h/delta^3) ) + o(1)`, without any hypothesis. If `d_1 > 0`, the
count `r`, where it is finite, has the normal law; if `d_1 = 0` the corollary says nothing
about it. The only unknown is the number `d_1`. The
statement "the tree of 1 has density one", which the handoff aims at, is `d_1 = 1`. By
Theorem 32, if for one `B >= L_*` the average of `d_G([0, 2^{B-x}))` against `pi` is at least
`1 - eps`, then `d_1 >= 1 - eps - C_A B^{1-A}`. Every integer below `2^71` is known to reach
1, so that average is 1 up to `2^{-71}` for `B = 71`; but `C_A` and `L_*` are not computed,
and with the constants unknown the conclusion is void.

**How slowly the proportion itself moves.** Theorem 32 gives a rate, `C_A B^{1-A}`, for
the average of `f` against `pi`. For `f(L)` itself the rate that is proved is much weaker
(Theorems 41 and 43 below), and the following explains why the proof gives no more. A function `e^{sL}` satisfies the harmonic
relation `f(L) = E f(L + log2 3 - a)` exactly when

    e^{s log2 3} = 2 e^s - 1          (Re s > -log 2).

`s = 0` is a root. There is no other root on the imaginary axis, because `log2 3` is
irrational; but for every `j` for which `j log2 3` is close to an integer there is a root
near `2 pi i j` whose real part is `-4 pi^2 ||j log2 3||^2 / delta^3` to leading order as
`||j log2 3|| -> 0`, where `||.||` is the distance to the nearest integer. (The leading term
is 4% off for `j = 53` and twice the true value for `j = 12`; the tables below use the
roots themselves, found by Newton's method.) Since `53 log2 3 = 84.0030`, a component of `f` that
oscillates 53 times per binary digit is damped by the factor 0.9952 per binary digit only,
and `665 log2 3 = 1054.00006` gives a component that loses only the proportion
`2 * 10^{-6}` of its size per binary digit.
So the proportion of an invariant set in `[2^L, 2^{L+1})` can approach its limit with
oscillations in `L` that are still present after hundreds of binary digits. (This is a
statement about exact solutions of the relation; `f` satisfies it up to `C_A L^{-A}`, and
nothing proves that a component seen at one scale persists.)

*The average of Theorem 32 does not see these oscillations.* For a root `s != 0` with
`Re s <= 0` the factorisation of Wiener and Hopf gives `E e^{-sH} = 1` (the walk `U` drifts
upwards, so for `Re s <= 0` the factor that belongs to its descending ladder heights is
at most the probability of ever returning below 0 in absolute value, and does not
vanish; the root `s = log 2` is of the other kind), and therefore
`int e^{s(B - x)} pi(dx) = e^{sB} (1 - E e^{-sH})/(s E H) = 0`. So `int f(B - x) pi(dx)`, the
quantity that determines the density up to `C_A B^{1-A}`, annihilates every exact
oscillating solution that stays bounded. The oscillations are a property of the raw
proportion `f(L)`, not an obstruction to finding the density from the set below `2^B`.
The obstruction is the error term itself, and part of it is known and not small. With
the stage that the proof of Corollary 31 uses (`M' = ceil(L^{1/8})`, `n = M' + 1`), the right
side of Proposition 30 is at least `sum_t min( p_n(t), 2 Osc_{M',n}(gamma_t) )` whatever `S`
is, and this sum, computed exactly by the fourth reviewer and again here with that
program, is 0.82, 0.75, 0.71, 0.66, 0.63 for `M' = 2, ..., 6`, that is, for every `L` up to
`6^8 = 1,679,616` binary digits. So the bound that this proof gives says nothing at any
height that can be verified, with whatever constants; what the constants are beyond is
not known.

**Measured for `3N + 1`.** For the set of all `N` whose orbit reaches 1 nothing can be
measured: every `N` that can be tested belongs to it. The sets of the remark above can be
measured. Let `G_a` be the set of the odd `N` whose orbit passes through `a`, and `f(L)` its
proportion among the odd `N` of `[2^L, 2^{L+1})` (`bin/inv_density 28 a`, all odd
`N < 2^28`):

| `L` | `f(L)` for `G_5` | `f(L) - sum_a 2^{-a} f(L + log2 3 - a)` | `f(L)` for `G_7` | the same difference |
|---|---|---|---|---|
| 10 | 0.93945 | +0.00098 | 0.18750 | +0.00391 |
| 14 | 0.93640 | -0.00031 | 0.19482 | +0.00037 |
| 18 | 0.93850 | +0.00038 | 0.19128 | -0.00013 |
| 22 | 0.93809 | -0.00004 | 0.19181 | +0.00028 |
| 26 | 0.93799 | +0.00000 | 0.19113 | -0.00002 |

About 93.8% of the odd integers below `2^28` come down through 5 and about 19.1% pass
through 7. (Nothing proved here excludes that these proportions tend to 0.) The
difference in the harmonic relation falls to the sampling error. The values of `f` do not
settle to four digits (for `G_5`: 0.93765, 0.93777, 0.93799 at `L = 25.5, 25.75, 26`, and
0.93770, 0.93778, 0.93799 one unit of `L` later), and the
movement is the oscillation that the roots above predict. With `f` sampled 2000 times per
unit of `L`, the amplitude of its component of frequency `j` on `[k, k + 1)` was measured
for `k = 20, ..., 26`. For `j = 12, 41, 53` it decreases by a nearly constant factor per
unit, and the factor is the one given by the root near `2 pi i j`. For `j = 29` and
`j = 106` the amplitudes are within a factor 10 of the sampling error and do not decrease
steadily; the column "measured" is the sixth root of the ratio of the last amplitude to
the first (`bin/inv_density 28 5 spectrum`):

| `j` | `||j log2 3||` | factor per unit of `L` from the root | measured, `G_5` | amplitude at `L = 26` | measured, `G_7` | amplitude at `L = 26` |
|---|---|---|---|---|---|---|
| 12 | 0.01955 | 0.9007 | 0.9011 | `1.4 * 10^{-4}` | 0.8925 | `1.3 * 10^{-4}` |
| 29 | 0.03609 | 0.8155 | 0.8105 | `7.4 * 10^{-6}` | 0.8294 | `9.0 * 10^{-6}` |
| 41 | 0.01654 | 0.9189 | 0.9191 | `5.9 * 10^{-5}` | 0.9144 | `2.6 * 10^{-5}` |
| 53 | 0.00301 | 0.9952 | 0.9946 | `1.3 * 10^{-4}` | 0.9949 | `2.3 * 10^{-4}` |
| 106 | 0.00603 | 0.9825 | 0.9854 | `1.7 * 10^{-5}` | 0.9930 | `1.7 * 10^{-5}` |

So the proportion of the odd integers that pass through 5 carries, at the scales `2^L`
with `L` from 20 to 27, a component of period `1/53` in `L` and amplitude `1.3 * 10^{-4}`
that falls by 3% over these seven binary digits. An exact solution with this root loses
half of its size in 143 binary digits. The raw proportion `f(L)` therefore moves by a few
times `10^{-4}` at every size that can be enumerated. This is a measurement and an exact
statement about the roots; Corollary 31, with its unknown constants, proves nothing at
these sizes.

*The average, measured.* `bin/inv_density 28 a average` computes
`g(B) = int f(B - x) pi(dx)` for the proportion `f(L)` of the set among the odd integers
below `2^L` (the `f` of Theorem 32). `H` is `phi + i` with `phi` in `(0, 1]` and an independent
`i` with `P(i >= m) = 2^{-m}`; `phi` is sampled a million times and `i` is summed
(`E H = 1.4494`). At the roots for `j = 12, 41, 53` the program finds
`|1 - E e^{-sH}| <= 0.0003`, the sampling error, against 0.75 and 0.86 at two frequencies
without a root. The values of `g` agree with those of the reviewer's independent program
to `2 * 10^{-6}`.

| `B` | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---|---|---|---|---|---|---|
| `f(B)` for `G_5` | 0.938204 | 0.938147 | 0.938110 | 0.938070 | 0.938020 | 0.938007 | 0.937997 |
| `f(B - 1/2)` for `G_5` | 0.937946 | 0.937899 | 0.937840 | 0.937786 | 0.937724 | 0.937685 | 0.937691 |
| `g(B)` for `G_5` | 0.937751 | 0.937783 | 0.937780 | 0.937760 | 0.937737 | 0.937723 | 0.937725 |
| `g(B)` for `G_7` | 0.191144 | 0.191269 | 0.191372 | 0.191341 | 0.191254 | 0.191185 | 0.191155 |

For `G_5` the raw proportion alternates by `3 * 10^{-4}` within each binary digit, and
`g(B)` moves by about `6 * 10^{-5}` in all, without that alternation. For `G_7` there remains a slow
movement of `2 * 10^{-4}` in `g`. What these values say about the limits is again a matter
of the unknown constants.

**The mirror map.** The map `N -> (3N - 1)/2^v` has three known cycles, and their basins
are invariant sets, each with a proportion near one third below `2^28`. Tao's paper, and therefore this note,
proves nothing about that map; but the relation of Corollary 31 has the same form there.
For the basin of 1 (`bin/inv_density 28 0`) the difference
`f(L) - sum_a 2^{-a} f(L + log2 3 - a)` is `-0.00724, +0.00235, -0.00116, -0.00004, -0.00006`
at `L = 10, 14, 18, 22, 26`, with `f(26) = 0.32677`, and the measured factors per unit of
`L` are `0.8999, 0.7962, 0.9123, 0.9968, 0.9800` for `j = 12, 29, 41, 53, 106`, against
`0.9007, 0.8155, 0.9189, 0.9952, 0.9825` from the roots. The basin proportions of the mirror
map show the same slow oscillation, with amplitude `2.9 * 10^{-4}` at frequency 12 and
`1.2 * 10^{-4}` at frequency 53 near `2^26`.

## Residue classes

Theorem 20 is about the offset `X_n` modulo `3^n`. The same proof gives a little more: the
offset of `n` steps is also mixed modulo `3^{n+e}`, for a small number `e` of further 3-adic
digits. With that, a stage may start from an arbitrary law of the residue modulo `3^e`, in
particular from one residue class, and an invariant set turns out to have the same density
in every residue class.

**Lemma 35 (characters finer than the number of variables).** Let `n >= 1`, `e >= 0`, let
`xi` in `Z/3^{n+e}` be not divisible by 3 and
`chi(x) = exp(-2 pi i xi (x mod 3^{n+e})/3^{n+e})`. Let `X_n`, `p` and `G` be as in Lemma 19
(`n` variables). Then for every `A > 0`

    | E( chi(X_n) G ) |  <=  C_A kappa^{e+1} n^{-A},        kappa = exp(eps^3/2),

with the absolute constant `eps` of T3.

*Proof.* Apply T3 with `n + e` in place of `n`; it gives `f` and a white set
`W = W_{n+e,xi}` in `{1, ..., floor((n+e)/2)} x Z`. Let `p` be even. The decomposition of
`X_n` into the terms `3^{2j-2} 2^{-b_[1,j]} (2^{a_{2j}} + 3)`, `j <= n/2`, and the conditional
independence of the `a_{2j}` do not depend on the modulus of the character, so as in the
proof of Lemma 19

    | E( chi(X_n) G ) |  <=  E prod_{j <= n/2} | f(3^{2j-2} 2^{-b_[1,j]}, b_j) |
                         <=  E exp( -eps^3 #{ j <= n/2 : b_j = 3, (j, b_[1,j]) in W } ).

Let `b_j` for `n/2 < j <= (n+e)/2` be further independent variables with the same law. There
are at most `(e+1)/2` such `j`, so the number in the last display is at least
`#{ j <= (n+e)/2 : b_j = 3, (j, b_[1,j]) in W } - (e+1)/2`, and by T3(b), for `n + e`, the
right side is at most `exp(eps^3 (e+1)/2) C_A (n+e)^{-A}`. For `p` odd condition on `a_1` as
in Lemma 19: `chi(X_n) = chi(2^{-a_1}) exp(-2 pi i xi' (X' mod 3^{n-1+e})/3^{n-1+e})` with
`xi' = xi 2^{-a_1}`, and the first case applies to the `n - 1` variables of `X'` with the
same `e` (for `n = 1` the bound is trivial). ∎

**Theorem 36 (the offset of `n` steps modulo `3^{n+e}`).** For every `A > 0` there is `C_A`
such that for `1 <= m <= n`, `e >= 0`, `0 <= p <= n` and `g_1, g_2 : Z -> [0, 1]`, the function

    gamma(Y) = E( 1[X_n = Y mod 3^{n+e}]  g_1(a_[1,p])  g_2(a_[p+1,n]) ),      Y in Z/3^{n+e},

has `Osc_{m,n+e}(gamma) <= C_A D_0^e m^{-A}`, with the absolute constant
`D_0 = sqrt(3) kappa`.

*Proof.* The push-forward of `gamma` to `Z/3^n` is the `gamma` of Theorem 20. By the
inequality used in Step 2 of its proof,
`Osc_{m,n+e}(gamma) <= Osc_{n,n+e}(gamma) + C_A m^{-A}`, and it remains to show
`Osc_{n,n+e}(gamma) <= C_A D_0^e n^{-A}`. Repeat Step 1 of the proof of Theorem 20 with `n`
in the place of `m`, and with the modulus `3^{n+e}` in place of `3^n` in the definition of
`eta`, in Plancherel's theorem and in the characters. The events, the splitting
`X_n = F_{k+1}(a_{k+1}, ..., a_1) + 3^{k+1} 2^{-l} X'` and the factorisation
`eta^(xi) = U(xi) V(xi)` are unchanged. Three things change.

* The frequencies in the sum are the `xi` in `Z/3^{n+e}` outside `3^e Z/3^{n+e}`:
  `xi = 3^j xi_1` with `0 <= j < e` and `xi_1` not divisible by 3.
* For such `xi`, `chi_xi(3^{k+1} 2^{-l} x) = exp(-2 pi i xi_2 (x mod 3^v)/3^v)` with
  `v = n'' + (e - j)` and `xi_2 = xi_1 2^{-l}`, not divisible by 3: a character finer than
  the number `n''` of variables of `X'` by `e - j <= e` digits. Lemma 35 gives
  `|V(xi)| <= C'_{A'} kappa^{e+1} n''^{-A'}`, and `n'' >= n/20` for `n >= 20`. No averaging
  of `G_2` is needed.
* `sum_xi |U(xi)|^2 <= 3^{n+e} 2^{-l} <= 3^e n^D`, because residues that are distinct
  modulo `3^n` are distinct modulo `3^{n+e}`.

So `Osc_{n,n+e}(eta)^2 <= C'_{A'}{}^2 kappa^{2e+2} (n/20)^{-2A'} 3^e n^D`, which is at most
`D_0^{2e} n^{-2A-8}` for `A' = A + 5 + D/2` and large `n`; the sum over the `n^3` triples
and the term `4 P(not E)` are as before. ∎

The bound has content for `e <= c_A log m` only. Some restriction is necessary: for a
given sum `t` the offset takes at most `binom(t-1, n-1) < 2^t` values, and for typical
`t` near `2n` that is less than the number `3^{n+e}` of residues once `e > 0.27 n`.

**Lemma 37 (a stage from an arbitrary law of the residue).** Lemma 21 holds for an
arbitrary probability law `nu` on `Z/3^M`, with the same `I'_t` and `nu'_t` (they do not
depend on `nu`) and with the right side

    16/K + sum_{t in S} Osc_{M', n+M}(gamma^0_t),       gamma^0_t(R) = E( 1[F_n(a) = R mod 3^{n+M}] 1[|a| = t] ),    a = Geom(2)^n.

By Theorem 36 each term of the sum is at most `C_A D_0^M M'^{-A}`.

*Proof.* Steps (i), (ii), (iii) and (vi) of the proof of Lemma 21 do not use the form of
`nu`. In (iv), given `t`, the residue `R(a, r) = F_n(a) + 3^n 2^{-t} r` is the sum of
`F_n(a)`, whose law given `|a| = t` is `gamma^0_t/p_n(t)`, and of an independent term. So
`rho_t` is a mixture of translates of `gamma^0_t/p_n(t)`. `Osc` is a seminorm and is not
changed by a translation, hence `Osc_{M',n+M}(rho_t) <= Osc_{M',n+M}(gamma^0_t)/p_n(t)`;
this replaces the equality in (v), and gives
`||Q_1 - Q_2|| <= sum_{t in S} Osc_{M',n+M}(gamma^0_t)`. The push-forward of `rho_t` to
`Z/3^{M'}` is the law of `F_n(a) mod 3^{M'}` given `|a| = t`, because `M' <= n`; that is the
`nu'_t` of (vii). Since `F_n(a) = X_n(a_n, ..., a_1)`, Theorem 36 applies to `gamma^0_t` with
`e = M`, `m = M'`, `p = n` and `g_1` the indicator of `t`. ∎

Let `d_G(I; r mod 3^k)` be the proportion of the odd integers `N = r mod 3^k` of `I` that
lie in `G`.

**Theorem 38 (an invariant set has the same density in every residue class modulo
`3^k`).** For every `A` there are `C_A` and `L_*` such that for every invariant set `G`,
every `L >= L_*`, every interval `I = [u, u + 2^L)` with real `u >= 0`, every
`0 <= k <= L/4` and every `r`,

    | d_G(I; r mod 3^k)  -  d_G(I) |  <=  C_A D_0^k L^{-A}.

Consequently, for `x >= 2` and `3^k <= x^{1/8}`,

    | #{ N odd in G, N <= x, N = r mod 3^k }  -  3^{-k} #{ N odd in G, N <= x } |  <=  C_A (D_0/3)^k x (log x)^{-A}.

The class of the multiples of 3, whose members have no predecessor, is included. As for
Theorem 36, the bound says something only for `k <= c_A log L`; and the count improves on
the trivial bound `x/3^k` only when `D_0^k <= (log x)^A / C_A`. (For the count, `C_A` is
enlarged so that the small `x` are covered.)

*Proof.* The uniform law on the odd `N = r mod 3^k` of `I` is `mu(I, nu)` with `M = k` and
`nu` the point mass at `r`. In the proof of Proposition 30 use Lemma 37 instead of Lemma 21
for the first system; the second system and the comparison of `R` and `Q` do not involve
`nu`. This gives

    | d_G(I; r mod 3^k)  -  E_c d_G(3^m 2^{-|c|} I) |  <=  q + 68/K + 2 sum_{t in S} Osc_{M',n+k}(gamma^0_t).

Take the parameters of the proof of Corollary 31. Now `K = 2^L/(2^{beta+1} 3^k) >= 2^{L/2}`
for large `L`, because `k log2 3 <= 0.4 L`, and by Lemma 37 with `A' = 8(A + 1)` the last
sum is at most `2 (2 lambda + 1) C_{A'} D_0^k L^{-A-1}`. So the left side is at most
`C_A D_0^k L^{-A}`, with `m = 1`. Corollary 31 says the same of `d_G(I)`.

For the count, write `[0, x)` as a union of disjoint intervals `[u_i, u_i + 2^{L_i})` with
distinct integers `L_i` (the binary expansion of `floor(x)`) and a last piece of length
below 1. The intervals with `L_i < (1/2) log2 x` contain at most `2 sqrt(x)` integers. For
the others `k <= L_i/4`, the number of odd `N = r mod 3^k` in the interval is
`2^{L_i - 1} 3^{-k}` up to 1, and the first part applies with `L_i >= (1/2) log2 x`: the error
of such an interval is at most `C_A D_0^k L_i^{-A} 2^{L_i - 1} 3^{-k} + 2`. The sum of these is
at most `C'_A (D_0/3)^k x (log x)^{-A} + 2 log2 x`, and `4 sqrt(x) + 2 log2 x` is below
`3^{-k} x (log x)^{-A}` for large `x` because `3^k <= x^{1/8}`. ∎

**Corollary 39 (invariant sets are equidistributed modulo `2^j 3^k`).** Let `G` be an
invariant set, with natural density `d(G)` among the odd integers. For all `j, k >= 0` and
every residue class modulo `2^j 3^k` that contains odd numbers, the natural density of `G`
among the odd integers of the class exists and equals `d(G)`.

*Proof.* For `j = 0` this is Theorem 38 with Theorem 32. Let `j >= 1` and let the class be
`N = x_0 mod 2^j`, `N = r mod 3^k`, with `x_0` odd. For odd `N` let `i` be the least index
with `|a^(i)(N)| >= j - 1`, and `a = a^(i)(N)`; then `i <= j - 1`. The set `C(a)` of the odd `N`
that give the tuple `a` is one residue class modulo `2^{|a|+1}` (T1), so it lies in one
class modulo `2^j`, and the odd integers of the class `x_0 mod 2^j` are the disjoint union
of the `C(a)` over a set `T` of tuples. For every `s` only finitely many `a` in `T` have
`|a| <= s`, and the others cover a set of odd integers of natural density at most
`j 2^{j-s}` (one of the first `j` valuations must exceed `s - j`).

Fix `a` in `T`, of length `i`. By step (ii) of the proof of Lemma 21 (with `n = i` and
`M = k`), `Aff_a` maps the odd `N` in `C(a)` with `N = r mod 3^k` that lie in an interval
`J` onto the odd `z = R(a, r) mod 3^{i+k}` of `Aff_a(J)`, and `N` is in `G` exactly when
`z = Syr^i(N)` is. By the case `j = 0`, `G` has the density `d(G)` among the odd `z` of that
class. Hence `G` has the density `d(G)` among the `N` in `C(a)` with `N = r mod 3^k`. Summing
over the finitely many `a` in `T` with `|a| <= s` and letting `s` tend to infinity gives the
claim. ∎

Remarks.

* Theorem 38 is uniform in the position `u` of the interval; Corollary 39 is not, because
  Theorem 32 is used for the scale.
* *What is known, and what is added.* That an invariant set has equal shares in residue
  classes is in the literature, for more moduli and with a weaker rate. Petojević and
  Tamura (arXiv:2611.39424) use that the orbits of `N` and `N + c` have met after `n`
  steps of `T` for all but a proportion `C sqrt((1 + log(2 + |c|))/n)` of the `N`, so that
  an invariant set is nearly invariant under the shift by `c`. Their Proposition 12.16:
  for every set `G` of positive integers with `1_G(N) = 1_G(T(N))` above a threshold `K`,
  every odd `d` with `(1 + log(2 + d))^2 <= (1/4) log2 x` and every `a`,

      | d #{N <= x in G, N = a mod d} / x  -  #{N <= x in G} / x |  <=  C log(2 + d)/sqrt(log x) + d (K + 5)/sqrt(x).

  Their Theorem 12.40 gives the same with `4 eps` on the right for all moduli up to
  `x^{kappa(eps)}`; they refer to Leen and to another source for earlier versions with odd
  moduli. So Corollary 39 is not new, and the equal shares modulo 35 measured below are an
  instance of their theorem. Theorem 38 adds the rate: `(log x)^{-A}` for every `A` instead
  of `(log x)^{-1/2}`, for the moduli `3^k`, with constants that do not depend on the set.
  They remark after their Proposition 12.16 that coalescence cannot give more than
  `(log x)^{-1/2}` at this depth and that another argument might; their Problem 14.6 asks
  whether arithmetic cancellation improves the bound. Theorem 38 bears on this for the map
  `3n + 1` and the moduli `3^k`, on the strength of Proposition 7.3 of Tao's paper; with
  constants that are not computed it is not the usable bound that the problem asks for.
* *The density a second time.* Let `F(x)` be the number of members of a `T`-invariant set
  up to `x` and `F_2(x)` the number of those that are `2 mod 3`. Every odd `N` has
  `T(N) = 2 mod 3`, so `F(x) = F(x/2) + F_2(3x/2) + O(1)`. Their Proposition 12.35 and
  Corollary 12.37 deduce from this identity and from their Propositions 12.29 and 12.30
  that the set has a natural density as soon as `|3 F_2(x) - F(x)| <= x h(log x)` with
  `h` integrable, and their Remark 12.38 notes that `(log x)^{-1/2}` is not integrable.
  Theorem 38 with `k = 1`, applied to the odd parts (`N = 2^v N'` is `2 mod 3` exactly when
  `N'` is `2^{1-v} mod 3`; sum over `v`), gives `|3 F_2(x) - F(x)| <= C_A x (log x)^{-A}`. So
  Theorem 32 also follows from Theorem 38 and their criterion, and their defect integral
  `int (F_2(x) - F(x)/3) x^{-2} dx` converges absolutely with the tail beyond `X` at most
  `C_A (log X)^{1-A}`. I read their propositions for this but did not check them line by
  line.
* For moduli prime to 6 no rate better than `(log x)^{-1/2}` is proved. For a prime `q >= 5` the
  residue of `Syr^n(N)` modulo `q` depends on that of `N`, and the argument of Theorem 38
  would need the mixing of the offsets `F_n(a)` modulo `3^n q`, that is, Proposition 7.3
  of the paper for characters of `Z/3^n q`. That is not in the paper.
* Measured (`bin/inv_density 28 a classes q`, the odd `N` of `[2^27, 2^28)`): for `G_5` the
  nine classes modulo 9 have the proportions 0.93793 to 0.93807 around 0.93799, and the
  largest deviation from the common value, in standard deviations of a binomial sample,
  is 0.9 (modulo 9), 0.9 (modulo 32), 1.7 (modulo 72); for `G_7` it is 2.0 (modulo 27) and
  2.3 (modulo 81). For the modulus 35, where only the rate `(log x)^{-1/2}` is proved, it
  is 1.7 for `G_7`.

## A rate for the density

Theorem 32 gives the limit without saying how fast it is approached. The errors of
Corollary 31 are summable, and this is enough for a rate. The rate is a small power of
`1/log x`, and its exponent depends on how well `log2 3` is approximated by rationals.
Write `theta = log2 3`, and `||x||` for the distance from the real `x` to the nearest
integer.

**Hypothesis D(nu).** `nu > 1`, `0 < c_0 <= 1`, and `|| j theta || >= c_0 j^{-nu}` for every
integer `j >= 1`.

D(13.3) holds. This follows from an estimate of Rhin (G. Rhin, *Approximants de Padé et
mesures effectives d'irrationalité*, Progress in Math. 71 (1987), 155–164), used in the
literature on cycles in the form `|u_1 log 2 + u_2 log 3| >= H^{-13.3}` for integers
`u_1, u_2` with `H = max(|u_1|, |u_2|)`. For `j >= 1` let `k` be the integer nearest to
`j theta`; then `j < k <= 2.1 j` and `|| j theta || = |j log 3 - k log 2| / log 2 >= (2.1 j)^{-13.3}`,
which is D(13.3) with `c_0 = 2.1^{-13.3}`.

I have not read Rhin's paper, and the conditions of his proposition are not in what I
read. Simons (arXiv:2205.10582, Section 3) applies "Rhin's proposition on p. 160 with
`u_0 = 0`" to two forms and writes that "Rhin's estimate leads to" `|Lambda| >= H^{-13.3}`
with `H` the larger coefficient; a search summary gives the condition `H >= 2`. If the
estimate should hold only for `H >= H_0`, D(13.3) still holds with some `c_0 > 0`, and
`eta` below is not affected; and `|| j theta || >= (2.1 j)^{-13.3}` holds for every
`j <= 2 * 10^6` by direct computation (check N19), so `c_0 = 2.1^{-13.3}` stands if
`H_0 <= 3 * 10^6`.

*Smaller `nu` from the literature (not verified, used only in remarks).* The exponents below
depend on `nu` alone; `c_0` only has to exist, and a bound valid for large `j` with an
ineffective threshold gives one, because `||j theta|| > 0` for every `j`. The linear
independence measure `nu(1, log 2, log 3)` is the least number such that for every
`nu' > nu(1, log 2, log 3)`, `|a + b log 2 + c log 3| >= H^{-nu'}` for all integer triples
`(a, b, c) != 0` with `H = max(|a|, |b|, |c|)` large. The case `a = 0`, with `H <= 2.1 j` as
above, gives D(nu') for every `nu' > nu(1, log 2, log 3)`. A search summary gives
`nu(1, log 2, log 3) <= 7.616` from Rhin's paper above (not read; its source is unclear:
Zudilin's survey, arXiv:math/0404523, read for this, states from that paper only
`mu(gamma) < 8.616` for each fixed nonzero `gamma` in `Q log 2 + Q log 3`, which concerns
the forms `p + q gamma` and does not give D(nu)). If the bound 7.616 holds, Theorem 41
holds with every `eta < 1/(2 * 7.616 + 2) = 0.0580` and Theorem 43 with every
`eta < 1/(2 * 7.616) = 0.0656`, against `0.0349` and `0.0375` from D(13.3). The smaller bound
`nu(1, ln 2, ln 3) <= 4.116201` is quoted by Draper and Saad (arXiv:2607.14503, 2026, read
for this sentence) as Theorem 1 of Bondareva, Luchin and Salikhov (Chebyshevskii Sbornik 19.1
(2018), 15–25). That paper's title and abstract concern the irrationality measure of `ln 3`,
that is, forms `a + b ln 3`; D(nu) needs forms in `ln 2` and `ln 3` with independent
coefficients, and I could not read the paper to see whether its Theorem 1 gives them. It is
not used. The statements and proofs below use D(13.3) only.

**Lemma 40 (the density varies slowly with the scale).** Let `G` be an invariant set and
`f(L) = d_G([0, 2^L))` for real `L`. There is an absolute `L_0` such that for `L >= L_0`

  (a) `|f(L + 1) - f(L)| <= 5 L^{-1/2}` and `|f(L + theta) - f(L)| <= 5 L^{-1/2}`;

  (b) `|f(L + s) - f(L)| <= s + 6 * 2^{-L}` for every `s >= 0`;

  (c) under D(nu), with `eta = 1/(2 nu + 2)`: `|f(L + t) - f(L)| <= C L^{-eta}` for
      `|t| <= 1` and `L >= L_1`, where `C` and `L_1` depend only on `nu` and `c_0`.

*Proof.* (b) Let `O(x)` be the number of odd integers in `[0, x)` and `G(x)` the number of
those in `G`, so that `|O(x) - x/2| <= 1/2` and `f(L) = G(2^L)/O(2^L)`. Put `x = 2^L`,
`x' = 2^{L+s}`. Then `G(x') = G(x) + D` with `0 <= D <= O(x') - O(x)`, and

    f(L + s) - f(L)  =  D/O(x')  -  (G(x)/O(x)) (1 - O(x)/O(x')).

Both terms on the right lie between 0 and `w = 1 - O(x)/O(x')`, so the left side is at most
`w` in absolute value, and
`w <= (x' - x + 2)/(x' - 1) <= (1 - 2^{-s}) + 3/(x' - 1) <= s + 6 * 2^{-L}` for `L >= 1`.

(a) Put `e(L) = f(L) - sum_{a >= 1} 2^{-a} f(L + theta - a)`. The interval
`3 * 2^{-a} [0, 2^L)` is `[0, 2^{L + theta - a})`, so by Corollary 31 with `A = 3`,
`|e(L)| <= C_3 L^{-3}` for `L >= L_*`; and `|e(L)| <= 1` for all `L`. Let `a_1, a_2, ...` be
independent and geometric, `S_k = a_1 + ... + a_k`, and `p_n(k) = P(S_n = k)`. Applying the
definition of `e` repeatedly,

    f(L)  =  E f(L + n theta - S_n)  +  R_n(L),        R_n(L) = sum_{k < n} E e(L + k theta - S_k).

Let `n <= L/8 + 1`. On the event `S_n <= L/2` all the arguments `L + k theta - S_k`, `k < n`,
are at least `L/2`. By T2 the complement has probability at most `C exp(-c L)`. So
`|R_n(L)| <= n C_3 (L/2)^{-3} + n C exp(-c L) <= 1/L` for large `L`.

Take `n = floor(L/8)`. Then

    f(L + 1) - f(L)  =  sum_k ( p_n(k + 1) - p_n(k) ) f(L + n theta - k)  +  R_n(L + 1) - R_n(L).

The sequence `p_n(k) = binom(k-1, n-1) 2^{-k}` increases up to `k = 2n - 2`, takes the same
value at `2n - 1`, and decreases afterwards (the ratio `p_n(k+1)/p_n(k)` is
`k/(2(k - n + 1))`). So `sum_k |p_n(k+1) - p_n(k)| = 2 p_n(2n - 1) = binom(2n-2, n-1) 4^{-(n-1)}
<= (pi (n - 1))^{-1/2}`, which is below `2 L^{-1/2}` for large `L`. With the bound for `R_n`
this gives the first inequality.

For the second, `f(L + theta) = E f(L + (n+1) theta - S_n) + R_n(L + theta)` and
`f(L) = E f(L + (n+1) theta - S_{n+1}) + R_{n+1}(L)`. Since
`p_{n+1}(k) = sum_a 2^{-a} p_n(k - a)`,

    sum_k | p_{n+1}(k) - p_n(k) |  <=  sum_a 2^{-a} sum_k | p_n(k - a) - p_n(k) |  <=  sum_a 2^{-a} a (pi (n-1))^{-1/2}  =  2 (pi (n-1))^{-1/2},

which is below `4 L^{-1/2}`.

(c) *A covering.* Let `Q` be a large integer. By Dirichlet's theorem there are integers
`1 <= q <= Q` and `p` with `|q theta - p| < 1/Q`, and dividing both by their greatest common
divisor keeps this; so let them be coprime. By D(nu), `c_0 q^{-nu} <= 1/Q`, that is,
`q >= (c_0 Q)^{1/nu}`. For `0 <= i < q`, `|i theta - i p/q| < 1/Q`, and the numbers `i p/q`
run through all the multiples of `1/q` modulo 1. So for every real `t` there are
`0 <= i < q` and an integer `k` with

    | i theta - k - t |  <=  1/(2q) + 1/Q  <=  (c_0 Q)^{-1/nu},

the last for `Q >= Q_0(nu, c_0)`, because `nu > 1`.

*The chain.* Let `|t| <= 1` and `Q = ceil(L^{nu eta})`, and take `i, k` as above; then
`i < Q`, and since `|i theta - k - t| <= 1/(2q) + 1/Q <= 1`, `|k| <= i theta + 2 <= 2Q` and
`L + i theta - k >= L - 2`. Go from `L` to `L + i theta` in `i` steps of
`theta`, and from there to `L + i theta - k` in `|k|` steps of `1` or `-1`. All the points
passed are at least `L - 2`, so by (a) each step changes `f` by at most `6 L^{-1/2}`, and
`|f(L + i theta - k) - f(L)| <= 18 Q L^{-1/2} <= 36 L^{nu eta - 1/2} = 36 L^{-eta}`. The points
`L + i theta - k` and `L + t` differ by at most `(c_0 Q)^{-1/nu} <= c_0^{-1/nu} L^{-eta}`, so by
(b) the values of `f` there differ by at most `c_0^{-1/nu} L^{-eta} + 6 * 2^{2-L}`. ∎

**Theorem 41 (a rate for the density).** Assume D(nu) and put `eta = 1/(2 nu + 2)`. There
are `C` and `B_0`, depending only on `nu` and `c_0`, such that for every invariant set `G`,
with `d(G)` its natural density among the odd integers,

    | d_G([0, 2^B))  -  d(G) |  <=  C B^{-eta}        for all real B >= B_0,

and consequently `| #(G ∩ [1, x]) - d(G) x/2 | <= C x (log x)^{-eta}` for large `x`. By Rhin's
estimate this holds with `eta = 1/28.6 > 0.0349`.

*Proof.* Let `L >= B >= max(L_*, 2 L_1)`, and let `Lambda_k`, `tau` be as in the proof of
Theorem 32. It is shown there, from Corollary 31 alone, that

    | f(L) - E f(Lambda_tau) |  <=  C' / B^2

(the case `A = 3`). Put `V = B - Lambda_tau > 0`. If `tau = k` and `Lambda_{k-1} = B + y`,
then `a_k > y + theta` and `V = a_k - y - theta`. Given `Lambda_{k-1}` and `a_k > y + theta`,
the geometric variable `a_k` is `a_* + i`, where `a_*` is the least integer above
`y + theta` and `P(i >= m) = 2^{-m}`. So `V = (a_* - y - theta) + i` with a first term in
`(0, 1]`, and for integers `m >= 0`, `V > m` exactly when `i >= m`. Hence

    P(V > m)  =  2^{-m},        P(V > x)  <=  2^{1-x}   for real x >= 0,        E V <= 2.

On the event `V <= B/2`, go from `B` to `Lambda_tau` in at most `V + 1` steps of length at
most 1, through points that are at least `B/2`. By Lemma 40 (c),
`|f(Lambda_tau) - f(B)| <= (V + 1) C (B/2)^{-eta}`. Hence

    | E f(Lambda_tau) - f(B) |  <=  3 C (B/2)^{-eta}  +  2^{1 - B/2}  <=  C'' B^{-eta},

and `|f(L) - f(B)| <= C'' B^{-eta} + C'/B^2` for all `L >= B`. So `f(L)` satisfies the
Cauchy criterion as `L -> infinity`, its limit is `d(G)`, and letting `L -> infinity` gives the
claim. For the count, `f(log2 x) = G(x)/O(x)` in the notation of the proof of Lemma 40. ∎

Remarks.

* The proof does not use the renewal theorem. It proves the existence of the density
  again, by the Cauchy criterion.
* Theorem 32 and Theorem 41 say different things. Theorem 32 gives the density up to
  `C_A B^{1-A}` from the function `f` on a neighbourhood of `B`, weighted with `pi`.
  Theorem 41 gives it up to `C B^{-eta}` from the single number `f(B)`. The constants are
  those of T1 to T3 and are not computed.
* For a set invariant above a threshold `N_0`, Corollary 31 has the additional error
  `4 N_0 2^{-L/2}` (remark after Theorem 32), and Lemma 40 and Theorem 41 hold with `L_0`,
  `L_1` and `B_0` depending also on `N_0`.
* With Theorem 38: under D(nu), for every `A`, large `x` and `3^k <= x^{1/8}`, the number
  of odd `N <= x` in `G` with `N = r mod 3^k` is
  `3^{-k} (x/2) ( d(G) + O( (log x)^{-eta} + D_0^k (log x)^{-A} ) )`, with constants that
  depend on `A`, `nu` and `c_0` only.
* The statements are asymptotic in a strong sense. With `c_0 = 2.1^{-13.3}` the constant of
  Lemma 40 (c) is about 38 even if the imported constants are ignored, so that bound is
  below 1 only for `L` above `10^45`.
* *Why the approximation of `log2 3` by rationals enters.* The relation
  `f(L) = sum_a 2^{-a} f(L + theta - a)` has the exact solutions `e^{sL}` with
  `e^{s theta} = 2 e^s - 1` (section "Invariant sets"). For the root `s_j` near `2 pi i j`,
  `-Re s_j` is `4 pi^2 ||j theta||^2 / delta^3` to leading order as `||j theta|| -> 0`. Let
  `F_j(L) = 1/2 + (8 pi j)^{-1} Re e^{s_j L}` for `L >= 0` and `F_j(L) = 1/2` for `L < 0`.
  (The exponential alone will not do: it is unbounded for negative `L`, and a bounded
  solution of the relation on the whole line is constant.) `F_j` has values in `[0, 1]`,
  satisfies (b), satisfies the relation up to `2^{-L}/(8 pi j)` for `L >= 0` when
  `-Re s_j <= 0.1`, and differs from its limit `1/2` by about `(8 pi e j)^{-1}` at suitable
  `L` near `1/|Re s_j|`. If `||j theta||` is about `j^{-nu}` for infinitely many `j`, this is
  about `L^{-1/(2 nu)}`. So an argument that uses only (b) and the relation up to a summable
  error, as the proof above does, cannot give an exponent better than `1/(2 nu)` with
  constants uniform in the function; the proof gives `1/(2 nu + 2)`, and Theorem 43 below
  gives every exponent below `1/(2 nu)`. For `log2 3` one
  expects D(nu) for every `nu > 1`, which by Theorem 43 would give every exponent below
  `1/2` (Theorem 41 alone would give every exponent below `1/4`); and
  `(log x)^{-1/2}` is the limit of such arguments whatever `nu` is. Whether the
  densities of actual invariant sets converge faster I do not know. The oscillations
  measured for `G_5` and `G_7` have small amplitudes, about `10^{-4}`.
* *Relation to the literature.* Problem 14.6 of Petojević and Tamura (arXiv:2611.39424)
  asks for sharp bounds for `sup_{1/Lambda <= lambda <= Lambda} |F(lambda x)/(lambda x) - F(x)/x|`
  and for an effective remainder in the defect integral of their Proposition 12.35. They
  note that an effective modulus for the first follows from their pair estimate "using a
  finite net of translations generated by `log 2` and `log 3`"; that is the idea of
  part (c), and a bound of the kind of part (a) is within reach of their pair estimate
  (their Proposition 12.29 is a statement of this kind in the limit). Lemma 40 makes the
  modulus explicit, `C (log x)^{-eta}`. The step from slow variation to the limit with a rate (Theorem 41)
  uses that the errors of Corollary 31 are summable, which the bound `(log x)^{-1/2}` of
  the pair estimate is not (their Remark 12.38). I did not find Theorem 41 in what I read.

### Sharper forms

The two statements below were found after the review of Lemma 40 and Theorem 41, by
applying their proofs to themselves. Throughout, `G` is an invariant set, `d = d(G)`, and

    F_0 = f,        F_m(L)  =  int_0^1 F_{m-1}(L + t) dt     (m >= 1),

so that `F_m(L)` is the mean of `f(L + t_1 + ... + t_m)` over `0 <= t_i <= 1`: the proportion
averaged `m` times over one binary digit of the scale. Put
`omega_m(L) = sup_{y >= L} |F_m(y) - d|`, which is at most 1.

**Lemma 42 (differences against the distance from the limit).** For every `m >= 0` there is
an `L_0(m)`, not depending on the set, such that for `L >= L_0(m)`

    | F_m(L + 1)     - F_m(L) |  <=  2 L^{-1/2} omega_m(L/2)  +  L^{-m-1},
    | F_m(L + theta) - F_m(L) |  <=  4 L^{-1/2} omega_m(L/2)  +  L^{-m-1}.

For `m = 0` and `omega_0 <= 1` this is Lemma 40 (a).

*Proof.* Use Corollary 31 with `A = m + 3` in the proof of Lemma 40 (a): for `n <= y/8 + 1`,
`|R_n(y)| <= n C_A (y/2)^{-A} + n C exp(-c y) <= (1/4) y^{-m-1}` for large `y`. Averaging
`f(y) = E f(y + n theta - S_n) + R_n(y)` over `y = L + t_1 + ... + t_m` gives, for
`n <= L/8 + 1`,

    F_m(L)  =  E F_m(L + n theta - S_n)  +  R_n^(m)(L),        |R_n^(m)(L)| <= (1/4) L^{-m-1}.

Take `n = floor(L/8)`. Since `sum_k ( p_n(k+1) - p_n(k) ) = 0`,

    F_m(L + 1) - F_m(L)  =  sum_k ( p_n(k+1) - p_n(k) ) ( F_m(L + n theta - k) - d )  +  R_n^(m)(L + 1) - R_n^(m)(L).

For `k <= L/2` the argument `L + n theta - k` is at least `L/2`, so the bracket with `F_m` is
at most `omega_m(L/2)` in absolute value, and the sum of the `|p_n(k+1) - p_n(k)|` over
these `k` is at most `(pi (n-1))^{-1/2}`, which is below `1.9 L^{-1/2}` for large `L`. For
`k > L/2` the sequence `p_n` decreases (`L/2 >= 4n`), so the sum of the
`|p_n(k+1) - p_n(k)|` over these `k` is at most `P(S_n > L/2) <= C exp(-c L)` by T2, and the
bracket is at most 1. This gives the first inequality.

For the second, `F_m(L + theta) = E F_m(L + (n+1) theta - S_n) + R_n^(m)(L + theta)` and
`F_m(L) = E F_m(L + (n+1) theta - S_{n+1}) + R_{n+1}^(m)(L)`, so

    F_m(L + theta) - F_m(L)  =  sum_k ( p_n(k) - p_{n+1}(k) ) ( F_m(L + (n+1) theta - k) - d )  +  R_n^(m)(L + theta) - R_{n+1}^(m)(L).

Here `sum_k |p_n(k) - p_{n+1}(k)| <= 2 (pi (n-1))^{-1/2}` (proof of Lemma 40), the arguments
with `k <= L/2` are at least `L/2`, and the part with `k > L/2` is at most
`P(S_n > L/2) + P(S_{n+1} > L/2)`. ∎

**Theorem 43 (the raw proportion: every exponent below `1/(2 nu)`).** Assume D(nu). For
every `eta < 1/(2 nu)` there are `C` and `B_0`, depending only on `nu`, `c_0` and `eta`, such
that for every invariant set `G`

    | d_G([0, 2^B))  -  d(G) |  <=  C B^{-eta}        for all real B >= B_0.

By Rhin's estimate this holds with `eta = 0.0375` (the bound of Theorem 41 was
`1/28.6 = 0.0349...`; the supremum here is `1/26.6 = 0.0375...`).

*Proof.* Let `eta_0 = 0` and `eta_{k+1} = (1/2 + eta_k)/(nu + 1)`. Then
`1/(2 nu) - eta_{k+1} = ( 1/(2 nu) - eta_k )/(nu + 1)`, so `eta_k = (1 - (nu+1)^{-k})/(2 nu)`
increases to `1/(2 nu)`. Let `P_k` be the statement: `omega_0(L) <= C L^{-eta_k}` for large
`L`, with `C` and the bound for `L` depending only on `nu`, `c_0` and `k`. `P_0` holds with
`C = 1`. Assume `P_k`.

(i) By Lemma 42 with `m = 0`, for large `y` both `|f(y + 1) - f(y)|` and
`|f(y + theta) - f(y)|` are at most `4 y^{-1/2} C (y/2)^{-eta_k} + y^{-1} <= C' y^{-1/2 - eta_k}`
(`eta_k < 1/2`).

(ii) Repeat the chain of Lemma 40 (c) with `Q = ceil(L^{nu eta_{k+1}})`. There are at most
`3Q` steps, through points that are at least `L - 2`, and by (i) each changes `f` by at
most `C' (L - 2)^{-1/2 - eta_k}`. Since `nu eta_{k+1} - 1/2 - eta_k = -eta_{k+1}`, the chain
changes `f` by at most `C'' L^{-eta_{k+1}}`. The remaining distance is at most
`(c_0 Q)^{-1/nu} <= c_0^{-1/nu} L^{-eta_{k+1}}`, and Lemma 40 (b) applies to it. So
`|f(L + t) - f(L)| <= C''' L^{-eta_{k+1}}` for `|t| <= 1` and large `L`.

(iii) The proof of Theorem 41, with (ii) in the place of Lemma 40 (c), gives
`|f(B) - d| <= C B^{-eta_{k+1}}` for large `B`. This is `P_{k+1}`.

Given `eta < 1/(2 nu)`, take `k` with `eta_k >= eta`. For `nu = 13.3`,
`eta_3 = 0.03758 > 0.0375`. ∎

**Theorem 44 (averaged over binary digits: a rate without Diophantine input).** For every
`m >= 1` there are `C_m` and `B_m`, depending only on `m`, such that for every invariant
set `G`

    | F_m(B) - d(G) |  <=  C_m B^{-m/2}        for all real B >= B_m,

and `|F_m(L + s) - F_m(L)| <= C_m s L^{-m/2}` for `L >= B_m` and `0 <= s <= 1`. No Diophantine
property of `log2 3` is used; its irrationality enters only through Theorem 32, to identify
the limit with `d(G)`.

*Proof.* Let `Q_m` be the statement `omega_m(L) <= C_m L^{-m/2}` for `L >= B_m`. `Q_0` holds
with `C_0 = 1`. Let `m >= 1` and assume `Q_{m-1}`.

*Slow variation.* For `0 <= s <= 1`,

    F_m(L + s) - F_m(L)  =  int_s^{1+s} F_{m-1}(L + u) du - int_0^1 F_{m-1}(L + u) du  =  int_0^s ( F_{m-1}(L + u + 1) - F_{m-1}(L + u) ) du.

By Lemma 42 for `m - 1` and `Q_{m-1}`, for large `z`,
`|F_{m-1}(z + 1) - F_{m-1}(z)| <= 2 z^{-1/2} C_{m-1} (z/2)^{-(m-1)/2} + z^{-m} <= C' z^{-m/2}`.
Hence `|F_m(L + s) - F_m(L)| <= C' s L^{-m/2}` for large `L`.

*The limit.* The proof of Theorem 32 shows, from Corollary 31 alone, that for each `A >= 2`

    | f(L) - E f(Lambda_tau) |  <=  C'_A B^{1-A}        for L >= B >= L_*,

where `Lambda_0 = L` and `tau` is the first `k` with `Lambda_k < B` (`L_*` is that of
Corollary 31 and depends on `A`; below `A = m + 1`). If `L` and `B` are both
increased by `sigma >= 0`, the walk is translated by `sigma` and `tau` is unchanged; so
`|f(L + sigma) - E f(B + sigma - V)| <= C'_A B^{1-A}` with the same `V = B - Lambda_tau`.
Averaging over `sigma = t_1 + ... + t_m`,

    | F_m(L) - E F_m(B - V) |  <=  C'_A B^{1-A}.

By the proof of Theorem 41, `P(V > x) <= 2^{1-x}` and `E V <= 2`. On the event `V <= B/2`, go
from `B - V` to `B` in steps of length at most 1; all base points are at least `B/2`, so
`|F_m(B - V) - F_m(B)| <= C' V (B/2)^{-m/2}`. Hence, with `A = m + 1`,

    | F_m(L) - F_m(B) |  <=  2 C' (B/2)^{-m/2} + 2^{1 - B/2} + C'_A B^{-m}  <=  C_m B^{-m/2}        for all L >= B >= B_m.

As `L -> infinity`, `F_m(L) -> d` because `f(L) -> d` (Theorem 32). This is `Q_m`. (The
last display alone shows that `F_m` converges, and the induction runs with `lim F_1` in the
place of `d`: Lemma 42 holds for any constant in `[0, 1]` in that place. Theorem 32, and
with it the irrationality of `log2 3`, is needed only to know that this limit is the
natural density.) ∎

Remarks.

* *Three statements, three kinds of input.* Theorem 32: one particular weight `pi`, taken
  from the ladder heights of the walk, and every power of `1/B`. Theorem 44: weights that
  do not depend on the map (the `m`-fold convolution of the uniform law on one binary
  digit), and the power `m/2`. Theorem 43: no averaging, a power below `1/(2 nu)`, and the
  hypothesis D(nu). In counting form, with `G(y)` the number of odd members of `G` below
  `y`, Theorem 44 for `m = 1` reads

      (1/log 2) int_x^{2x} ( 2 G(y)/y ) dy/y  =  d(G) + O( (log x)^{-1/2} ).

* *Why averaging over a binary digit helps.* The slowly decaying solutions `e^{s_j L}` have
  `s_j` close to `2 pi i j`: nearly a whole number of cycles per binary digit. Averaging
  over one digit multiplies such a solution by `(e^{s_j} - 1)/s_j`, whose absolute value
  is `||j theta||/(delta j)` to leading order as `||j theta|| -> 0`. The factor is
  `1.3 * 10^{-4}` for `j = 53` and `0.003` for `j = 12` (the leading term is 1.5% too large
  for `j = 53` and 36% for `j = 12`). The slower a solution decays, the more the average
  removes of it.
* *The exponents.* `1/(2 nu)` in Theorem 43 is the bound found in the remark after
  Theorem 41. That bound is for a `theta` with `||j theta||` about `j^{-nu}` for infinitely
  many `j`, which nobody expects of `log2 3` with `nu = 13.3`. So what is exhausted, up to
  an arbitrarily small loss in the exponent, is the method with D(nu) as its only
  information on `theta`. In Theorem 44 a solution `j` with `||j theta||` a small multiple
  of `L^{-1/2}` (about `0.03 sqrt(m) L^{-1/2}`) contributes about `c_m L^{-m/2} j^{-m-1}`
  at `L`, with `c_1 = 1.75 * 10^{-3}`; at `||j theta|| = L^{-1/2}` itself the solution has
  already decayed by `e^{-552}`. For a fixed irrational `theta` these `j` tend to infinity
  with `L`. So the family shows that no exponent above `m/2` holds uniformly in `theta`,
  and no more than that. Under D(nu) more should be true; I have not pursued it.
* The constants `C` that the proof of Theorem 43 produces grow without bound as
  `eta -> 1/(2 nu)` (by a factor of about 75 for each step of the recursion), and those of
  Theorem 44 with `m` (by about `2^{m + 3/2}` per step). Nothing is shown about the best
  constants. Sets invariant above a threshold are covered as in the remarks
  after Theorem 41.

*Measured* (`bin/inv_density 28 5 average`; `f(B)` is the proportion of `G_5` among the odd
integers below `2^B`, the last two rows use the set up to `2^{B+1}` and `2^{B+2}`):

| `B` | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|
| `f(B)` | 0.938204 | 0.938147 | 0.938110 | 0.938070 | 0.938020 |
| `f(B + 1/2)` | 0.937899 | 0.937840 | 0.937786 | 0.937724 | 0.937685 |
| `int f(B - x) pi(dx)` | 0.937751 | 0.937783 | 0.937780 | 0.937760 | 0.937737 |
| `F_1(B)` | 0.937818 | 0.937781 | 0.937743 | 0.937716 | 0.937708 |
| `F_2(B)` | 0.937800 | 0.937761 | 0.937728 | 0.937709 | 0.937716 |

The raw proportion alternates by `3 * 10^{-4}` within every binary digit. The averages do
not; `F_1` and `F_2` drift by `10^{-4}` over these four digits and the average against `pi`
by half of that. Nothing here says how far they are from the limit.

## The levels of a tree

Corollary 34 gives the distribution function of the number of odd steps to 1 on a block.
This section gives the density: how many members of a block need *exactly* `j` steps. In
the mean over `Lambda`, the answer is a normal density times a fixed function of the
fractional part of `Lambda + j log2 3`; and the sum of `1/N` over the level `j` of a tree converges to
`(1/2) ln(4/3)` times the density of the tree. The statements are for an arbitrary root,
because they are meant to be used for two trees at once.

Fix an odd `a >= 1`. For odd `N` let `r_a(N)` be the least `k >= 0` with `Syr^k(N) = a`,
and infinity if there is none; `r_1` is the count `r` of the handoff. The *levels* of the
tree of `a` are the sets `B_j = B_j(a) = { N : r_a(N) = j }`. So `B_0 = {a}`, and `B_j` is
the set of the odd `N != a` with `Syr(N)` in `B_{j-1}`. Their union `P(a)` is the set of
the odd `N` whose orbit passes through `a`. For every odd `N != a`, `N` is in `P(a)`
exactly when `Syr(N)` is, so `P(a)` has a natural density `d(P(a))` among the odd integers
(Theorem 32 with the remark on sets invariant above a threshold); `d(P(1)) = d_1`. Put

    W_j  =  W_j(a)  =  sum_{N in B_j(a)} 1/N.

Notation. `theta = log2 3`, `delta = 2 - theta`. For real `Lambda` let
`I_Lambda = [2^Lambda, 2^{Lambda+1})`, let `n(Lambda)` be the number of odd integers in
`I_Lambda`, and let `g_j(Lambda)` be the proportion of them that lie in `B_j(a)` (zero when
`n(Lambda) = 0`; this is the case for `Lambda <= -1`, and for `0 < Lambda <= log2 3 - 1`);
`g_{-1} = 0`. For a function `f` on the line,

    (V f)(Lambda)  =  sum_{k >= 1} 2^{-k} f( Lambda + theta - k ),

the mean of `f` after one step of the walk of Theorem 32. `V` does not increase the
`L^1` norm and preserves the integral. Since `3 * 2^{-k} I_Lambda = I_{Lambda+theta-k}`,
Corollary 31 for `I = I_Lambda` reads `| d_G(I_Lambda) - (V d_G(I_.))(Lambda) | <= C_A Lambda^{-A}`.
The lemma says the same for each level separately, with the level lowered by one.

**Lemma 45 (one step, level by level).** For every `A` there are `C_A` and `L_*` such that
for every odd `a >= 1` and every real `Lambda >= max(L_*, 2 log2 a)`,

    sum_{j >= 0} | g_j(Lambda) - (V g_{j-1})(Lambda) |  <=  C_A Lambda^{-A}.

*Proof.* Use Proposition 30 for `I = I_Lambda` (length `l = 2^Lambda`) with the trivial
law, `m = 1` and the parameters of the proof of Corollary 31, so that `n = M' + 1`,
`K = 2^{Lambda-beta-1} >= 2^{Lambda/2}`, `q <= Lambda^{-A}` and
`2 sum_{t in S} Osc <= Lambda^{-A}`. Let `E_i = { z odd : r_a(z) = i }` for `i >= 0` and
`E_i` empty for `i < 0`. In the notation of that proof:

(i) Let `y` be uniform on the odd integers of `I_Lambda` and `t` the sum of its first `n`
valuations. If `t` is in `S`, then `t <= beta`, and for `k < n`
`Syr^k(y) >= 2^{-t} y >= 2^{Lambda-beta} = 2K > a`, because `K >= 2^{Lambda/2} >= a`. So
none of `y, ..., Syr^{n-1}(y)` is `a`, and `r_a(y) = n + r_a(Syr^n(y))` (both sides may be
infinite). Hence `P(r_a(y) = j)` and `P_1(E_{j-n})` differ by at most
`P(r_a(y) = j, t not in S) + P(Syr^n(y) in E_{j-n}, t not in S)`, and

    sum_j | g_j(Lambda) - P_1(E_{j-n}) |  <=  2 P(t not in S)  <=  2 (q + Err),

since `P(t not in S)` is the mass of `P_1^rest`.

(ii) Let `c` be geometric and, given `c`, `y''` uniform on the odd integers of
`3 * 2^{-c} I_Lambda = I_{Lambda+theta-c}`; then `P(r_a(y'') = j - 1) = (V g_{j-1})(Lambda)`.
Let `t''` be the sum of the first `M'` valuations of `y''`. If `c + t''` is in `S`, then
for `k < M'` `Syr^k(y'') >= 2^{-t''} y'' >= 3 * 2^{Lambda-beta} > a`, so
`r_a(y'') = M' + r_a(Syr^{M'}(y''))`. As in (i), with `j - 1 - M' = j - n`,

    sum_j | (V g_{j-1})(Lambda) - P_2(E_{j-n}) |  <=  2 (mass of P_2^rest)  <=  2 (q + 18/K).

(iii) For any two finite measures and disjoint sets `E_i`,
`sum_i |P_1(E_i) - P_2(E_i)| <= 2 sup_E |P_1(E) - P_2(E)|` (take for `E` the union of the
`E_i` on which the difference is positive, and the union of the others). By
Proposition 30 this is at most `2 (q + 68/K + 2 sum_{t in S} Osc)`.

Adding the three: the left side of the lemma is at most
`6 q + 204/K + 6 sum_{t in S} Osc <= 9 Lambda^{-A} + 204 * 2^{-Lambda/2}`. ∎

Only the first inequality of Proposition 30 is used, the one for arbitrary sets. The tree
enters through the identity `r_a(y) = n + r_a(Syr^n(y))` alone.

**Theorem 46 (the levels of a tree).** Let `a >= 1` be odd,
`eps_j = int_R | g_j - V g_{j-1} | dLambda`, and let `N_J` be the least member of the
union of the `B_j(a)`, `j >= J` (infinity if these are empty). Let `A >= 2`, let
`C_A` and `L_* = L_*(A) >= 1` be those of Lemma 45 (`L_*` may be enlarged), and
`L_a = max(L_*, 2 log2 a)`.

(a) `sum_j eps_j <= 2 (L_a + theta) + C_A`, and for every `J` with
`log2 N_J >= L_a + theta`,

    sum_{j > J} eps_j  <=  C_A ( log2 N_J - theta )^{1-A}.

(b) `W_j(a)` is finite for every `j`, it converges as `j -> infinity`, and

    lim_{j -> infinity} W_j(a)  =  (1/2) ln(4/3) d(P(a))  =  0.143841... d(P(a)).

For the `j` with `log2 N_j >= L_a + theta` the difference is at most
`C'_A (log2 N_j)^{1-A}`, with `C'_A` independent of `a`.

(c) Let `xi(N)` be the fractional part of `log2 N + r_a(N) theta`, and `mu_j` the measure
on the circle `R/Z` that puts the mass `2/N` at `xi(N)` for every `N` in `B_j(a)`. Then
`mu_j` converges weakly to a measure `mu` of total mass `ln(4/3) d(P(a))`. The 1-periodic
functions `H_j(u) = sum_{m in Z} g_j(u - j theta + m)` converge in `L^1(0,1)` to

    Psi(u)  =  int 2^{frac(x - u)} mu(dx),

with `|| H_j - Psi ||_{L^1(0,1)} <= sum_{i > j} eps_i`. In particular
`ln(4/3) d(P(a)) <= Psi <= 2 ln(4/3) d(P(a))` and `int_0^1 Psi = delta d(P(a))`.

*Proof.* Write `e(Lambda)` for the left side of Lemma 45, so that
`sum_j eps_j = int e`.

(a) `g_j(Lambda) = 0` for `Lambda <= -1`, hence `(V g_{j-1})(Lambda) = 0` and
`e(Lambda) = 0` for `Lambda <= -theta`. Always
`e <= sum_j g_j + V sum_j g_{j-1} <= 2`. For `Lambda >= L_a`, `e(Lambda) <= C_A Lambda^{-A}`.
So `int e <= 2 (L_a + theta) + C_A int_{L_a}^infinity Lambda^{-A} dLambda`, and the last
integral is at most 1 if `L_* >= 1`. For `j > J` the term `|g_j - V g_{j-1}|(Lambda)` is zero
unless `I_Lambda` contains a member of `B_j`, or some `I_{Lambda+theta-k}`, `k >= 1`,
contains a member of `B_{j-1}`. Such a member is at least `N_J` and is below
`2^{Lambda+theta}`. So the terms with `j > J` vanish for `Lambda <= log2 N_J - theta`,
and `sum_{j>J} eps_j <= int_{log2 N_J - theta}^infinity e <= C_A (log2 N_J - theta)^{1-A}`.
(`N_J -> infinity`, since every integer has one value of `r_a`.)

(b) *The integrals converge.* `int V g_{j-1} = int g_{j-1}`, so
`| int g_j - int g_{j-1} | <= eps_j`, and `int g_0 <= 1`. So `int g_j` converges, to a
limit `ell`, with `| int g_j - ell | <= sum_{i>j} eps_i` and `int g_j <= 1 + sum_i eps_i`.

*The integrals are the sums `W_j`.* A member `N` of `B_j` lies in `I_Lambda` for
`log2 N - 1 < Lambda <= log2 N`, and contributes `1/n(Lambda)` to `g_j(Lambda)` there. The
number of odd integers in an interval of length `2^Lambda` differs from `2^{Lambda-1}` by
less than 1, so, where `n(Lambda) >= 1`, `n(Lambda) >= 2^{Lambda-2}` and
`| 1/n(Lambda) - 2^{1-Lambda} | <= 8 * 4^{-Lambda} < 32/N^2`. Since
`int_{log2 N - 1}^{log2 N} 2^{1-Lambda} dLambda = 2/(N ln 2)`,

    | int g_j  -  (2/ln 2) W_j |  <=  32 sum_{N in B_j} N^{-2}  <=  32 W_j / N_j.

Also `n(Lambda) <= 2^{Lambda-1} + 1 <= 3N/2` there, so `W_j <= (3/2) int g_j`. So `W_j` is
finite and bounded, `32 W_j/N_j -> 0`, and `W_j` converges to `(ln 2 / 2) ell`.

*The limit.* Let `D = sum_j g_j`; `D(Lambda)` is the proportion of `P(a)` among the odd
integers of `I_Lambda`, and `D(Lambda) -> d(P(a))` as `Lambda -> infinity`, because the
density exists. For `0 < sigma < ln 2` and an integrable `f` vanishing on
`(-infinity, -theta]` put `f^(sigma) = int f(Lambda) e^{-sigma Lambda} dLambda`. Then
`(V f)^ = v f^` with

    v(sigma)  =  sum_k 2^{-k} e^{-sigma (k - theta)}  =  e^{sigma theta} / (2 e^sigma - 1),

and `v(sigma) = 1 - delta sigma + O(sigma^2)`, `0 < v(sigma) < 1` on `(0, ln 2)`
(the logarithm of `v` is convex and vanishes at 0 and at `ln 2`). With
`eta_j = g_j - V g_{j-1}` (`eta_0 = g_0`), `g_j^ = v g_{j-1}^ + eta_j^`, hence
`g_j^ = sum_{i <= j} v^{j-i} eta_i^`. Here `|eta_i^(sigma)| <= e^{sigma theta} eps_i <= 3 eps_i`
for `i >= 1`. Summing over `j`,

    int D(Lambda) e^{-sigma Lambda} dLambda  =  ( sum_{i >= 0} eta_i^(sigma) ) / ( 1 - v(sigma) ).

Multiply by `sigma` and let `sigma -> 0`. The left side tends to `d(P(a))`, because `D` is
bounded and converges to it. On the right `sigma/(1 - v(sigma)) -> 1/delta`, and
`sum_i eta_i^(sigma) -> sum_i int eta_i = lim_j int g_j = ell` by dominated convergence.
So `ell = delta d(P(a))`, and `(ln 2 / 2) delta = (1/2) ln(4/3)`.

*The rate.* `| W_j - (ln 2 / 2) ell | <= (ln 2 / 2)( sum_{i>j} eps_i + 32 W_j/N_j )`. By (a),
`W_j <= C (1 + log2 a)`; and `N_j >= a^2` when `log2 N_j >= L_a + theta`. So the second
term is at most `C (1 + log2 N_j)/N_j`.

(c) *The functions `H_j`.* For integrable `f` let `(Pi f)(u) = sum_{m in Z} f(u + m)`;
`|| Pi f ||_{L^1(0,1)} <= || f ||_{L^1(R)}`. `H_j(u) = (Pi g_j)(u - j theta)`. Since the steps
of `V` are `theta` minus an integer, `(Pi V g_{j-1})(u - j theta) = (Pi g_{j-1})(u - (j-1) theta) = H_{j-1}(u)`.
So `H_j - H_{j-1} = (Pi eta_j)( . - j theta)` and `|| H_j - H_{j-1} ||_{L^1(0,1)} <= eps_j`:
the `H_j` converge in `L^1(0,1)`, to a limit `H_infinity` with
`|| H_j - H_infinity ||_{L^1(0,1)} <= sum_{i>j} eps_i`.

*`H_j` and `mu_j`.* For `N` in `B_j` exactly one of the intervals `I_{u - j theta + m}`,
`m` in `Z`, contains `N`: the one with `Lambda = log2 N - frac(xi(N) - u)`. There
`1/n(Lambda)` is within `32/N^2` of `2^{1-Lambda} = (2/N) 2^{frac(xi(N) - u)}`. So for all `u`

    | H_j(u)  -  int 2^{frac(x - u)} mu_j(dx) |  <=  32 W_j / N_j.

*Fourier coefficients.* For an integer `k` and a finite measure `nu` on the circle, the
`k`-th Fourier coefficient of `u -> int 2^{frac(x-u)} nu(dx)` is
`nu^(k) int_0^1 2^t e^{2 pi i k t} dt = nu^(k) / (ln 2 + 2 pi i k)` (substitute
`t = frac(x - u)`). By the last display and the convergence of the `H_j`, the Fourier
coefficients of `u -> int 2^{frac(x-u)} mu_j(dx)` converge to those of `H_infinity`; so
`mu_j^(k) -> (ln 2 + 2 pi i k) H_infinity^(k)` for every `k`. The `mu_j` are positive
measures of bounded mass `2 W_j`; so they converge weakly, to a measure `mu` with these
coefficients and with the mass `lim 2 W_j = ln(4/3) d(P(a))`. The bounded function `Psi`
of the statement then has the Fourier coefficients of `H_infinity`, so the two are equal
almost everywhere. The bounds for `Psi` follow from `1 <= 2^{frac} < 2` and
`int_0^1 2^t dt = 1/ln 2`, with `ln(4/3)/ln 2 = delta`. ∎

**Theorem 47 (exactly `j` steps: a local limit theorem over the scale).** Let
`phi_j(Lambda) = (4 pi j)^{-1/2} exp( -(Lambda - j delta)^2 / (4j) )`, the normal density
with mean `j delta` and variance `2j`. For every odd `a >= 1`, with `Psi` of Theorem 46,

    int_R | g_j(Lambda)  -  phi_j(Lambda) Psi(Lambda + j theta) | dLambda   ->   0        (j -> infinity).

*Proof.* Let `eps > 0`. Choose `j_0` with `sum_{i > j_0} eps_i <= eps`, put `f = g_{j_0}`,
and choose `M` with `int_{Lambda > M} f <= eps`; let `f^M = f 1[Lambda <= M]`. Let
`j = j_0 + k`.

*Step 1.* `|| g_j - V^k f || <= sum_{j_0 < i <= j} eps_i <= eps` (induction on `k`:
`g_j - V^k f = eta_j + V (g_{j-1} - V^{k-1} f)`), and `|| V^k f - V^k f^M || <= eps`. Norms
without index are in `L^1(R)`.

*Step 2.* `(V^k f^M)(Lambda) = sum_s p_k(s) f^M(Lambda + k theta - s)`, where `p_k(s)` is
the probability that `k` independent geometric variables have the sum `s`. By the local
limit theorem for lattice variables (the geometric law has span 1, mean 2 and variance 2),
`sup_s | sqrt(k) p_k(s) - (4 pi)^{-1/2} exp( -(s - 2k)^2/(4k) ) | -> 0`. `f^M` vanishes
outside `(-1, M]`, so only the `s` with `|s - Lambda - k theta| <= M + 1` occur; for these
`s - 2k` differs from `Lambda - k delta` by at most `M + 1`, and the function
`x -> exp(-x^2/(4k))` has a derivative of absolute value at most `k^{-1/2}`. So, with
`phi~_k(Lambda) = (4 pi k)^{-1/2} exp( -(Lambda - k delta)^2/(4k) )` and
`F^M = Pi f^M <= M + 2`,

    | (V^k f^M)(Lambda)  -  phi~_k(Lambda) F^M(Lambda + k theta) |  <=  rho_k k^{-1/2} (M + 2),        rho_k -> 0,

for all `Lambda`. Fix `T` and let `k` be so large that `T sqrt(k) >= 2 (M + 2)`. On
`|Lambda - k delta| <= T sqrt(k)` the integral of the left side is at most
`2 T (M + 2) rho_k`. Outside: `V^k f^M` is the density of `x + s - k theta`, with `x` of
density `f^M` (not normalised) and `s` an independent sum of `k` geometric variables; `|x| <= M + 1`, so
by Chebyshev's inequality its integral over `|Lambda - k delta| > T sqrt(k)` is at most
`(8/T^2) || f^M ||`. For the other term we use that for a 1-periodic `F >= 0` and real `c`

    int_{|Lambda - k delta| > T sqrt(k)} phi~_k(Lambda) F(Lambda + c) dLambda  <=  (8/T^2) int_0^1 F,
    int_R phi~_k(Lambda) F(Lambda + c) dLambda  <=  2 int_0^1 F.

(Cut the region into intervals of length 1 going outwards from `k delta ± T sqrt(k)`.
`phi~_k` decreases away from `k delta`, so on each interval it is at most its mean over
the interval before it. This gives the first bound with the normal mass beyond
`T sqrt(k) - 1 >= T sqrt(k)/2`, which is at most `8/T^2`. The second is the same with the
two intervals next to `k delta` added, on which `phi~_k <= 1/2`.) Since
`int_0^1 F^M = || f^M || <= 1 + sum_i eps_i =: C_1`,

    limsup_k || V^k f^M - phi~_k F^M( . + k theta) ||  <=  16 C_1 / T^2.

*Step 3.* `F^M( . + k theta)` and `H_{j_0}( . + j theta) = (Pi f)( . + k theta)` differ by
at most `eps` in `L^1(0,1)`, and `H_{j_0}` and `Psi` by at most `eps`. By the second bound
of Step 2, `|| phi~_k ( F^M( . + k theta) - Psi( . + j theta) ) || <= 4 eps`.

*Step 4.* `phi~_k` and `phi_j` are normal densities with means `k delta`, `(k + j_0) delta`
and variances `2k`, `2(k + j_0)`; `|| phi~_k - phi_j || -> 0` as `k -> infinity`. `Psi` is
bounded. So `|| (phi~_k - phi_j) Psi( . + j theta) || -> 0`.

Together, `limsup_j || g_j - phi_j Psi( . + j theta) || <= 6 eps + 16 C_1/T^2` for all `T`
and `eps`. ∎

Remarks.

* *What the theorem says about a block.* The proportion of the odd integers of
  `[2^Lambda, 2^{Lambda+1})` that reach `a` in exactly `j` steps is
  `phi_j(Lambda) Psi(frac(Lambda + j theta))` up to an error whose integral over all
  `Lambda` tends to 0, while the integral of the main term is `delta d(P(a))`. So, if
  `d(P(a)) > 0`, the error is small against the main term for all `Lambda` in
  `|Lambda - j delta| <= T sqrt(j)` outside a set of measure `o(sqrt(j))`. It is not a
  statement for every block. At an atom of `mu` the function `Psi` jumps, so no formula
  of this form can hold uniformly near it; whether `mu` has atoms is not known. The
  convergence is slow: see the measured sizes below.
* *The count oscillates with the budget.* The phases `frac(Lambda + j theta)` of
  consecutive `j` differ by `0.585`. `Psi` is constant only if `mu` is a multiple of
  Lebesgue measure (its Fourier coefficients are `mu^(k)/(ln 2 + 2 pi i k)`). That `mu` is
  not such a multiple is measured, not proved: for `a = 1` the measured `mu` leaves three
  quarters of the circle empty, and the measured `Psi` runs between `0.75 delta` and
  `1.24 delta`. So the number of starts of a block with exactly `R` odd steps rises and
  falls by a quarter to a third from one `R` to the next. The distribution function of
  Corollary 34 does not show this.
* *The measure `mu`.* If the orbit of `N` reaches `a` after `j` steps with the valuations
  `a_1, ..., a_j`, then `2^{a_1 + ... + a_j} a = 3^j N prod_{k<j} (1 + 1/(3 N_k))` with
  `N_k = Syr^k(N)`, so `xi(N)` is the fractional part of
  `log2 a - sum_{k < j} log2( 1 + 1/(3 N_k) )`. The sum is dominated by the small members
  of the orbit. For `a = 1` the last odd number before 1 is 5, 21, 85, ..., and through 5
  the sum is at least `log2(16/15) = 0.093`; in the measurement below the sum stays below
  `0.33` on all but a negligible part of the mass, which puts the orbits through 5 on
  `[0.672, 0.907]` and the others (through 85, 341, ...) just below 1. For a root `a`
  whose tree has no small members (a hypothetical second tree: all its members exceed
  `2^71`) every term of the sum is below `2^{-72}`, and one expects `mu` to be close to a
  point mass at `frac(log2 a)`: the levels of such a tree would form a comb, with `Psi(u)`
  close to `ln(4/3) d(P(a)) 2^{frac(log2 a - u)}`. This is a description, not an
  obstruction: nothing here excludes such a tree.
* *Two trees.* If the orbit of `e` does not reach 1, `P(1)` and `P(e)` are disjoint and

      lim_j ( W_j(1) + W_j(e) )  =  (1/2) ln(4/3) ( d_1 + d(P(e)) )  <=  (1/2) ln(4/3).

  The tree of 1 has density one exactly when `W_j(1) -> (1/2) ln(4/3)`, and positive
  density exactly when `W_j(1)` does not tend to 0. For every root, the sum of the
  reciprocals over a level neither grows nor dies out unless the density is 0: this is
  the reciprocal layer mass that the handoff lists among its secondary quantities, and
  its limit is now tied to the density. If the positive lower density of
  Mazur's preprint (not refereed; every step checked here and independently reviewed, including its analytic input
  from an earlier paper of his, down to Tao's published Proposition 1.14) holds, then `d(P(e)) > 0` for every `e`
  prime to 3, and every such `W_j(e)` has a positive limit.
* *No rate without knowing the tree.* The bounds are in terms of `N_j`, the least number
  that needs at least `j` steps. For `a = 1` and the `j` up to several hundred this is
  small (27 needs 41 steps), and the bound says nothing; `W_j(1)` is in fact far from its
  limit up to about `j = 46` (35% above at `j = 41`, 11% to 15% above at `j = 42` to `46`),
  and 2% to 4% above up to `j = 70` (table below), because of a few small numbers with
  long orbits.
* The theorem for the union of all levels is Corollary 31 and Theorem 32; the Abelian
  argument in (b) uses the existence of the density and nothing else from Theorem 32.
* *The constant.* `(1/2) ln(4/3)` is the reciprocal of `2/ln(4/3) = 6.952`, the constant
  that the stochastic models give for the total stopping time divided by `ln n`
  (Lagarias and Weiss 1992, and the survey of Kontorovich and Lagarias, arXiv:0910.1944,
  as I recall them; not reread for this note). Those are statements about models. (b) is
  the same constant as a theorem about the levels of a tree, with the density of the
  tree as a factor. Pratiher (arXiv:1608.03600v8, November 2026, Section 7; read) states
  as a conjecture an "octave law" with the same constant: the mean number of points of
  an orbit in `[y, 2y)` that lie in a class `r` modulo `3^k` tends to
  `(2 ln 2 / ln(4/3)) P(Syrac(Z/3^k Z) = r)`. That is a statement about the sum of
  `d(P(a))` over the `a` of an octave; (b) is about the levels of one tree, and I do not
  see that either implies the other.

*Measured* (`src/levels.c`, `src/levels_report.py`). The part of `W_j(1)` below `2^30` is
summed exactly; the part between `2^30` and `2^126` is estimated from `4 * 10^8` starts
with `log2 N` uniform, each followed to 1 with exact arithmetic (none was lost). The
standard error is `10^{-4}` for `j >= 80`. For `j >= 150` the cut at `2^126` begins to
remove mass (the reviewer of this section estimates 0.1% at `j = 150`; I have not
recomputed that). The limit of Theorem 46 with `d_1 = 1` is `0.143841`. The entries for
`j <= 12` are from a computation without sampling (the tree below `2^22` exactly, closed
above by the point masses of Proposition 51; lower and upper values agree to `10^{-7}`).

| `j` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| `W_j(1)` | 1 | 0.263293 | 0.453326 | 0.145947 | 0.204503 | 0.310255 | 0.275862 | 0.150686 | 0.134569 | 0.109042 |

| `j` | 20 | 28 | 40 | 50 | 60 | 80 | 100 | 120 | 130 | 140 |
|---|---|---|---|---|---|---|---|---|---|---|
| `W_j(1)` | 0.10346 | 0.10836 | 0.16553 | 0.14940 | 0.14735 | 0.14459 | 0.14431 | 0.14420 | 0.14383 | 0.14384 |

| levels | 10 to 39 | 40 to 69 | 70 to 99 | 100 to 129 | 130 to 150 |
|---|---|---|---|---|---|
| mean of `W_j(1)` | 0.11740 | 0.15342 | 0.14482 | 0.14408 | 0.14384 |
| least, largest | 0.0997, 0.1729 | 0.1464, 0.1937 | 0.1442, 0.1468 | 0.1438, 0.1444 | 0.1436, 0.1440 |

The same for the roots 5 and 7 (`2 * 10^8` starts each); `d` is the density from the
weighted average of Theorem 32 (`bin/inv_density`), `0.93772` to `0.93778` for 5 and
`0.1911` to `0.1914` for 7:

| root | mean of `W_j` over the levels 100 to 129 | divided by `(1/2) ln(4/3)` | levels 130 to 150 | divided by `(1/2) ln(4/3)` |
|---|---|---|---|---|
| 5 | 0.13511 | 0.93928 | 0.13487 | 0.93767 |
| 7 | 0.02751 | 0.19126 | 0.02747 | 0.19098 |

The measure `mu` for `a = 1` (levels 110 to 140 together): total mass `0.28796`, against
`ln(4/3) = 0.28768`. In 128 equal cells of the circle, all of the mass lies in the cells
86 to 116 and 126, 127, that is, in `[0.672, 0.914)` and `[0.984, 1)`. `Psi/delta` at
`u = 0, 0.1, ..., 0.9`: 1.193, 1.113, 1.038, 0.969, 0.904, 0.843, 0.787, 0.828, 1.137, 1.228; its mean is `1.001`; the least and largest values on the 128 cells are `0.75` at `u = 0.67`
and `1.24` at `u = 0.88` (Theorem 46 allows `ln 2 = 0.69` to `2 ln 2 = 1.39`).

Theorem 47 on three blocks (all odd integers of the block, exact). The columns are the
proportion with exactly `R` steps and its ratio to `phi_R(L) Psi(frac(L + R theta))`, with
the `Psi` measured above:

| `R` | `2^26`: proportion | ratio | `2^30`: proportion | ratio | `2^32`: proportion | ratio |
|---|---|---|---|---|---|---|
| 54 | 0.011315 | 0.950 |  |  |  |  |
| 56 | 0.014992 | 0.958 |  |  |  |  |
| 58 | 0.017182 | 0.940 |  |  |  |  |
| 60 | 0.015915 | 0.950 |  |  |  |  |
| 62 | 0.014149 | 0.961 |  |  |  |  |
| 64 | 0.012520 | 0.973 | 0.012100 | 0.983 |  |  |
| 66 | 0.011018 | 0.984 | 0.010826 | 0.985 |  |  |
| 68 | 0.015314 | 0.993 | 0.015034 | 0.968 |  |  |
| 70 | 0.016554 | 1.026 | 0.016427 | 0.988 | 0.015942 | 0.986 |
| 72 |  |  | 0.015058 | 0.993 | 0.014818 | 0.992 |
| 74 |  |  | 0.013269 | 0.999 | 0.013188 | 0.997 |
| 76 |  |  | 0.011627 | 1.004 | 0.011673 | 1.001 |
| 78 |  |  | 0.010128 | 1.007 | 0.010276 | 1.004 |
| 80 |  |  | 0.014919 | 1.033 | 0.015018 | 1.012 |
| 82 |  |  |  |  | 0.015388 | 1.025 |
| 84 |  |  |  |  | 0.013755 | 1.017 |

The table covers the even `R` within 8 of `L/delta`, the centre of the bell. There the
ratio is within 6% of 1 at `2^26` and within 3.5% at `2^32`, while the proportion itself
moves by up to a factor `1.5` from one `R` to the next. Away from the centre the
agreement is worse: over `|L - R delta| <= sqrt(2R)` the ratio runs from `0.88` to `1.20`
at `2^26`, from `0.86` to `1.18` at `2^30` and from `0.87` to `1.14` at `2^32`, and
`sum_R |proportion - main term|` is `0.19`, `0.17` and `0.17` (the proportions sum to 1). The convergence of Theorem 46 is not the
cause: at the levels 54 to 85 the level sums are above the limit, and the ratios at the
centre are below 1. The cause is the bell itself, which is displaced and skew at these
levels.

The function `g_j` sampled directly (`bin/levels profile`, `src/levels_profile.py`:
`4 * 10^8` pairs, `Lambda` uniform on `[0, 126)` and `N` uniform among the odd integers of
`I_Lambda`; `Psi` as measured above; the `L^1` distances on bins of width `1/8`, where
sampling contributes at most `0.01`):

| `j` | 40 | 60 | 80 | 100 | 120 | 140 | 160 |
|---|---|---|---|---|---|---|---|
| `int g_j` (the limit is `delta = 0.41504`) | 0.4778 | 0.4254 | 0.4172 | 0.4168 | 0.4160 | 0.4145 | 0.4147 |
| mean of `Lambda` on the level, minus `j delta` | 0.74 | 3.04 | 3.50 | 3.58 | 3.64 | 3.64 | 3.59 |
| variance of `Lambda` on the level, minus `2j` | 24.9 | -4.4 | -13.1 | -13.8 | -16.6 | -18.4 | -24.4 |
| `int abs(g_j - phi_j Psi( . + j theta))` over `int g_j` | 0.46 | 0.20 | 0.17 | 0.15 | 0.15 | 0.14 | 0.13 |
| the same with the bell centred at `j delta + 3.6` | 0.38 | 0.22 | 0.16 | 0.12 | 0.10 | 0.09 | 0.08 |

So at the levels that can be reached the error of Theorem 47 is a seventh of the mass,
and it falls slowly. Most of it is a displacement: the level `j` is centred near
`j delta + 3.6`, not at `j delta`, which is `O(j^{-1/2})` in `L^1` and does not contradict
the theorem. The displacement has an exact source. Taking first moments in
`g_j = V g_{j-1} + eta_j` (`V` moves the first moment by `delta` times the mass, and
`sum_j int |Lambda| |eta_j|` is finite by Lemma 45 with `A > 2`):

    int Lambda g_j dLambda  =  delta sum_{i < j} int g_i  +  sum_{i <= j} int Lambda eta_i,
    sum_{i <= j} int Lambda eta_i  ->  int Lambda ( D - V D ) dLambda,     D(Lambda) = sum_i g_i(Lambda),

where `D(Lambda)` is the proportion of the odd integers of `I_Lambda` that lie in `P(a)`. So
the first moment of the level `j` is `delta` times the total mass of the earlier levels,
plus a term that converges. If the level masses converge fast enough for
`sum_i (int g_i - delta d(P(a)))` to converge, the centre of the level `j` is
`j delta + c(a) + o(1)` with

    c(a)  =  ( delta sum_i ( int g_i - delta d(P(a)) )  +  int Lambda ( D - V D ) dLambda ) / ( delta d(P(a)) ).

For `a = 1`, with `D = 1` wherever the block has an odd integer,
`int Lambda (D - V D) dLambda = 1 - delta^2/2`, so the second term is
`1/delta - delta/2 = 2.20`; the measured first term is `1.48`
(levels up to 160), so `c(1) = 3.68`, against the measured `3.58` to `3.66` at the levels
100 to 150. The excess mass of the early levels (the numbers below 1000 with long orbits)
is what moves every later level up. That the series converges is not proved: it needs a
rate in Theorem 46 (b), which depends on the tree. The identity for the first moment and
the value of `c(1)` were found by the reviewer of this section; I have rederived the
identity and recomputed both terms.

The left side of Lemma 45 for `a = 1` (all levels, exact):

| `Lambda` | 8 | 12 | 16 | 20 | 24 | 28 |
|---|---|---|---|---|---|---|
| `sum_j abs(g_j - V g_{j-1})` | 0.26074 | 0.06691 | 0.01974 | 0.00497 | 0.00125 | 0.00033 |

It falls like `5 * 2^{-Lambda/2}`. The lemma proves `C_A Lambda^{-A}`.

## The three counts of the handoff inside one window

The handoff compares three windows, `D = [x, x + L)`, `2D = [2x, 2x + 2L)` and
`3D = [3x, 3x + 3L)`, through `C_R(D) + C_R(2D) - C_S(3D)`, where `C_T(W)` is the number of
`n` in `W` with `r(n) <= T` (here `n` runs over all integers, `r(2n) = r(n)`, and for an
infinite budget `T` the condition is that `r(n)` is finite). Its
first priority asks to "write down exactly how many new hits in `3D` are required" for
each window, and to "keep gains and losses together inside each window". §2.1 of
`notes/findings.md` does the first exactly, with two comparison edges `n -> 3n` and
`n -> 3n + 1` for every member. This section does both, up to an error that is small for
every single window: the count in `3D` is three times a count in `2D`, so the whole
expression lives in the window `2D`, and the only comparison left is between the
neighbours `2n` and `2n + 1`. The tool is Lemma 45 for an arbitrary window.

For `n` in `D` the window `2D` has the even member `2n`, with `r(2n) = r(n)`, and the odd
member `2n + 1`. For a budget `T` (which may be infinite) put

    Ev_T(D) = #{ n in D : r(n) <= T }  =  C_T(D),          O_T(D) = #{ n in D : r(2n + 1) <= T },

the hits at budget `T` among the even and among the odd members of `2D`. So
`C_T(2D) = Ev_T + O_T` exactly.

**Lemma 48 (Lemma 45 for an arbitrary window).** For a real interval `J` let `g_j(J)` be the
proportion of the odd integers of `J` that lie in `B_j(a)` (zero if `J` contains no odd
integer), and `g_{-1} = 0`. For every `A` there are `C_A` and `L_*` such that for every odd
`a >= 1`, every real `u >= 0` and every real `Lambda >= L_*`, with `I = [u, u + 2^Lambda)`,

    sum_{j >= 0} | g_j(I) - sum_{k >= 1} 2^{-k} g_{j-1}( 3 * 2^{-k} I ) |  <=  C_A Lambda^{-A} + 6 a 2^{-Lambda/2}.

*Proof.* The proof of Lemma 45 with `I` in the place of `I_Lambda`; Proposition 30 and the
parameters of Corollary 31 are for arbitrary `u`. Two steps change, because `I` may now
contain small numbers.

In (i), `Syr^k(y) >= 2^{-t} y >= 2^{-beta} y > a` holds when `y > 2^beta a`. There are at
most `2^{beta-1} a + 1` odd integers up to `2^beta a` and at least
`2^{Lambda-1} - 1 >= 2^{Lambda-2}` in `I`, and `2^{beta-1}/2^{Lambda-2} = 1/K`; so
`P(y <= 2^beta a) <= a/K + 2^{2-Lambda} <= 2a/K`. The bound of (i) becomes
`2 (q + Err) + 4a/K`.

In (ii), for a given `c <= beta - M'` and `c + t''` in `S`, `Syr^k(y'') >= 2^{-t''} y'' > a`
for `k < M'` holds when `y'' > 2^{beta-c} a`. There are at most `2^{beta-c-1} a + 1` odd
integers up to that bound and at least `3 * 2^{Lambda-c-1} - 1 >= 2^{Lambda-c}` in
`3 * 2^{-c} I`; the proportion is at most `a/(4K) + 2^{c-Lambda} <= a/(4K) + 1/(2K) <= a/K`.
The bound of (ii) becomes `2 (q + 18/K) + 2a/K`.

Together: `6q + 204/K + 6 sum Osc + 6a/K`, and `K >= 2^{Lambda/2}`. ∎

**Proposition 49 (the three counts inside `2D`).** Let `x >= 1` and `L >= 1` be integers,
`l = log2 L`, and `l + 1 >= L_*`. Let `R, S` be budgets, finite or infinite. Then

    | C_R(D) + C_R(2D) - C_S(3D)  -  [ 2 (Ev_R - O_R)  -  3 (O_{S+1} - O_R) ] |  <=  e(D),

    e(D)  =  3 L ( C_A (l+1)^{-A} + 6 * 2^{-(l+1)/2} )  +  log2 L  +  4,

with `S + 1 = infinity` when `S` is infinite; `e(D)` does not depend on `x`. The middle step is

    | C_S(3D)  -  3 O_{S+1}(D) |  <=  e(D):

at every budget, the hits in `3D` are three times the hits among the odd members of `2D`
one budget later.

*Proof.* Let `I = [2x, 2x + 2L)`, of length `2^{l+1}`; its odd integers are the `2n + 1`,
`n` in `D`, so there are `L` of them and `O_T = L sum_{j <= T} g_j(I)` (levels of the tree
of 1). An integer of `3D` is `2^v m` with `m` odd in `2^{-v} * 3D = 3 * 2^{-(v+1)} I`, and
`r(2^v m) = r(m)`. So, with `J_k = 3 * 2^{-k} I` and `n_k` the number of odd integers in
`J_k`,

    C_S(3D)  =  sum_{k >= 1} n_k sum_{j <= S} g_j(J_k).

`J_k` has length `3L/2^{k-1}`, so `|n_k - 3L/2^k| < 1`. Let `k_0 = ceil(log2(3L))`. For
`k <= k_0` the term `(n_k - 3L/2^k) sum_{j<=S} g_j(J_k)` is below 1 in absolute value. For
`k > k_0`: `sum_{k > k_0} n_k` is the number of the multiples of `2^{k_0}` in `3D`, which
is at most 1 because `3D` has `3L <= 2^{k_0}` members, and `sum_{k > k_0} 3L/2^k <= 1`; both
sums are non-negative, so these terms together are at most 1 in absolute value. Hence
`C_S(3D)` differs from `3L sum_k 2^{-k} sum_{j<=S} g_j(J_k)` by less than
`k_0 + 1 <= log2 L + 4`, whatever `x` is. By
Lemma 48 for `a = 1`, summed over `j <= S + 1`, the last sum over `k` is within
`C_A (l+1)^{-A} + 6 * 2^{-(l+1)/2}` of `sum_{j <= S+1} g_j(I) = O_{S+1}/L`. This is the middle
step. Now `C_R(D) + C_R(2D) = 2 Ev_R + O_R`, and
`2 Ev_R + O_R - 3 O_{S+1} = 2 (Ev_R - O_R) - 3 (O_{S+1} - O_R)`. ∎

**Corollary 50 (the shortfall of the handoff, and two sets).** Let `x`, `L`, `l`, `R`,
`S` and `e(D)` be as in Proposition 49. (a) For
`b_{R,S}(D) = [ C_R(D) + C_R(2D) - C_S(3D) ]_+ / L`,

    | L b_{R,S}(D)  -  [ 2 (Ev_R - O_R)  -  3 (O_{S+1} - O_R) ]_+ |  <=  e(D).

(b) Let `G` be an invariant set and `G'` its complement among the odd integers, extend
both to all positive integers by `2^v m` in `G` exactly when `m` is, and let
`Delta_G(D) = #(G ∩ D) + #(G ∩ 2D) - #(G ∩ 3D)`. Then `Delta_G(D) + Delta_{G'}(D) = 0`
exactly, `|Delta_G(D)| <= max( 2 #(G' ∩ 2D), #(G' ∩ 3D) )`, and

    | Delta_G(D)  -  2 ( #{ n in D : 2n in G } - #{ n in D : 2n + 1 in G } ) |  <=  3 L C_A (l+1)^{-A} + log2 L + 4.

So the shortfalls of the two sets in a window, `[Delta_G]_+` and `[Delta_{G'}]_+`, add up
to `|Delta_G|`, which is twice the difference between the number of members of `G` among
the even and among the odd members of `2D`, up to the same error. If `G` is only
invariant above a threshold `N_0` (remark after Theorem 32), the first two statements
hold unchanged and the third holds with `12 N_0 L 2^{-(l+1)/2}` added on the right.

*Proof.* (a) is Proposition 49, because `|[s]_+ - [t]_+| <= |s - t|`. (b) The three windows
have `L + 2L - 3L = 0` members in total, which gives the first statement. For the second,
`Delta_G = -Delta_{G'} = #(G' ∩ 3D) - #(G' ∩ D) - #(G' ∩ 2D)` and
`#(G' ∩ D) <= #(G' ∩ 2D)`, because `2n` is in `G'` when `n` is. For the third repeat
the proof of Proposition 49 with Corollary 31 for `I` in the place of Lemma 48:
`#(G ∩ 3D) = sum_k n_k d_G(J_k)`, `L d_G(I) = #{ n in D : 2n + 1 in G }`, and
`#(G ∩ D) + #(G ∩ 2D) = 2 #{ n in D : 2n in G } + #{ n in D : 2n + 1 in G }`. For a set
invariant above `N_0`, Corollary 31 has the additional error `4 N_0 2^{-(l+1)/2}` for the
window `I`, which is multiplied by `3L`. ∎

Remarks.

* *Size of the error.* The windows of the handoff at the half-level `i` have
  `log2 L >= floor(k^{1/4}) - 2`, where `k > i/2` is the first level of the run. For them
  `e(D)/L <= C'_A i^{-A/4}` for every `A`, while the target of the missing estimate is
  `M/(sqrt(i) (ln i)^2)`. So in the band average of the handoff's Section 4 the three counts
  of each window can be replaced by the expression in `2D` at a cost below the target, and
  no pair estimate is needed for that. The statement is for every window, not in the mean.
  The constants are those of Tao's estimate and are not explicit; on real windows the
  largest error found is 1 to 2 times `2^{-l/2}` (below), which is not small for the
  lengths 64 to 4096 of the data in `notes/findings.md`.
* *Demand and supply.* At budget `R` the demand of a window is twice the excess of the
  hits among the even members of `2D` over the hits among its odd members. Every odd
  member of `2D` whose count lies in `(R, S + 1]` pays three units. Nothing outside the
  window `2D` appears.
* *Why there is a demand at all, and why `S = R + 2` is not enough in the mean.* An odd
  member `2n + 1` moves to `3n + 2` with one odd step, an even member `2n` to `n` with
  none; the odd member is then `log2 3` binary digits higher and has used a step, so on
  average it needs `1 + theta/delta = 2/delta = 4.82` more odd steps than its even
  neighbour. Heuristically the mean of `2 (Ev_R - O_R)/L` over the windows at one height is
  therefore `(4/delta) rho(R) = 9.64 rho(R)`, where `rho(R)` is the proportion of the
  starts at that height with `r = R` (smoothed over a few `R`), and the mean of the supply
  is `3 (S + 1 - R) rho(R)`. The mean of the signed three-count is then
  `(9.64 - 3 (S + 1 - R)) rho(R)`: positive for `S <= R + 2`, negative from `S = R + 3` on.
  This is measured below and not proved: the central limit theorem of Corollary 34 has an
  error `o(1)`, and the difference is of order `rho ~ 1/sqrt(h)`. The heuristic is for `R`
  at the mean count; away from it the coefficient changes with the slope of the density
  of the count (measured at 60 digits, with `S = R + 2`: `0.6` at the mean count, `0.3`
  twelve budgets below it, zero 24 budgets below it and negative further down). If it
  holds, then at `S = R + 2` (the least value the handoff's budget rule
  `R_{i+1} >= R_i + 2` allows) and `R` at or above the mean count the average over all
  windows of the shortfall is at least `0.64 rho(R)`, which near the mean count is of
  order `1/sqrt(i)` without a logarithm. The band average of the
  handoff counts only the windows whose hit fraction lies in a band, so this is not a
  statement about `E_i` itself; for `E_i` the measurement is that of §3 of
  `notes/findings.md`.
* *Two sets at infinite budgets.* By (b), with true fates the positive parts for a set
  and for its complement add up to `2 |Ev - O|/L`, up to the error of (b): up to that
  error, a window contributes exactly when `2D` is divided unevenly between its even and
  its odd members. A window `2D` all of whose members share their fate contributes at
  most that error, and so does one divided into two runs of consecutive members (up to
  `2/L` more). It need not contribute nothing: for the root 7, `L = 64` and `x = 10367`,
  no member of `2D` passes through 7 and four members of `3D` do, so `Delta_G = -4`. Also
  by (b), `|Delta_G|/L` is at most four times the larger of the proportions of the
  complement in `2D` and in `3D`. So at infinite budgets the missing estimate for the tree
  of 1 follows from density one with the rate `(sqrt(i) (ln i)^2)^{-1}`; and if the
  handoff's Steps 2 to 5 go through at infinite budgets as its text describes them for
  finite ones (I have not verified those steps), it implies density one along a sequence
  of cutoffs. Corollary 50 puts no bound on it.
* *Two trees inside the same map.* The orbits through 7 form a set `G = P(7)` of measured
  density `0.19`, and the rest of the tree of 1 has density `0.81` (if the conjecture
  holds). `P(7)` is invariant above the root and not invariant: 7 is in it and
  `Syr(7) = 11` is not. It has a natural density `d` (remark after Theorem 32), and
  Corollary 50 (b) holds for it with the additional term `84 L 2^{-(l+1)/2}`, which is
  larger than `L` for the lengths of the table below. So for these windows the corollary
  proves nothing, and what follows is a measurement. All fates are known, so the
  three-count with true fates can be measured for two real trees of the map `3n + 1`,
  with no need for the mirror map.

  The result (below). For windows of a fixed length at `K` binary digits the mean over
  all windows of `[Delta_G]_+/L` is of order `1/sqrt(K)` up to `K = 65536`, and the same for
  the other sign; at the length 64 it is `0.56/sqrt(K)` for `K >= 16384` (`0.43` and `0.51`
  at `K = 256` and `1024`). The constant falls with the length, more and more slowly: at
  `K = 256` it is `0.61, 0.44, 0.35, 0.30, 0.28, 0.26` for `L = 16, 64, ..., 16384`. With the
  indicator of a band (the proportion of `G` in `D` between 0.4 and 0.6) the two signs
  together are `0.18, 0.21, 0.23` times `1/sqrt(K)` at `L = 64` for `K = 256, 1024, 4096`,
  with no decay in `K`, and they fall with the length as the mean over all windows does.

  This is not the handoff's `E_i`. There the band has the length 1/50, and the length of
  the windows grows with the height: `log2 L` lies between `w - 1` and `2.5 w`, where
  `w = floor(k^{1/4})` and `k` is about `2K`. In the first table of the two trees below,
  the rows with such lengths are `L = 64` at `K <= 1024`, `L = 256` at `K <= 4096` and
  `L = 1024` at `K = 1024, 4096`; no row with `K >= 16384` is one. At the lengths with
  `log2 L = w` or `w - 1` (`L = 16, 64, 256` at `K = 256, 1024, 4096`) the band means of the
  two signs together are `0.22, 0.21, 0.15` times `1/sqrt(K)`, the last with a sampling
  error of `0.02`; the handoff's inequality asks for a decrease in proportion to
  `(ln i)^{-2}`, which would be `0.22, 0.15, 0.10`. The data do not decide between a
  constant, a slow decrease and a power of `log2 L`; if the decrease with the length
  seen at fixed height (about `(log2 L)^{-1/2}` for the band, between `log2 L = 4` and
  `14`) continued at the handoff's lengths, the band mean would be below the handoff's
  target at very large heights. So the measurements do not show that the handoff's
  inequality fails for the tree of 7. (An earlier version of this remark said that they
  do; the review corrected it.)

  What can be said is conditional. The handoff's Steps 2 to 5, as its text describes
  them, use nothing that distinguishes the root 1 from the root 7, or a set from its
  complement; I have not verified those steps. Suppose that they are valid and that the
  inequality held with true fates both for `P(7)` and for its complement, each with its
  seed. Then each of the two sets would have density one along a sequence of cutoffs,
  and since `P(7)` has a natural density, `d = 1` and `1 - d = 1`. So if those steps are
  valid and `0 < d < 1` (measured: `0.19`; not proved), the inequality fails for `P(7)` or
  for its complement at whatever lengths the steps allow, although both are trees of
  the same map and satisfy everything in this note. A proof of the inequality for the
  tree of 1 would then have to use something that these two sets do not have, and the
  only such thing in sight is that the complement of the tree of 1 is small, which is
  the conclusion.

*Measured.* (`src/three_counts.py`; windows at random heights of 20 to 160 binary digits,
six windows per row, budgets from 40 below to 40 above the median count in steps of 4,
and `S - R = 0, 2, 8, 30`.) The largest and the mean value of `|left side - right side|/L` in
Proposition 49:

    digits   l = 6             l = 8             l = 10            l = 12
             largest  mean     largest  mean     largest  mean     largest  mean
    20       0.2344   0.0599    0.1055   0.0270    0.0449   0.0155    0.0225   0.0053
    40       0.2031   0.0465    0.0703   0.0236    0.0449   0.0122    0.0186   0.0054
    80       0.1875   0.0432    0.0742   0.0229    0.0527   0.0115    0.0151   0.0050
    160      0.1406   0.0296    0.1211   0.0370    0.0547   0.0153    0.0164   0.0059
    2^{-l/2}:        0.125             0.0625            0.0312            0.0156

The error does not depend on the height. In these rows its largest value is between
0.97 and 1.94 times `2^{-l/2}` and its mean between 0.24 and 0.59 times; six windows are
few, and the reviewer's sample of 200 windows per cell, with every budget, has the
largest value between 1.7 and 2.1 times `2^{-l/2}` (2.2 for one small window) and the mean
between 0.28 and 0.40 times. The proposition proves `C_A l^{-A}`.

The mean of the signed three-count over `2 * 10^6` random 60-digit `n`
(`bin/three_mean 60 2000000`; mean count `142.4`), divided by the proportion `rho(R)` of
`r(n) = R`, both averaged over nine consecutive budgets:

    R      rho(R)      S = R - 1    S = R    S = R + 2    S = R + 3
    82     0.003420      7.39        4.79     -0.81        -3.79
    94     0.005682      7.88        5.13     -0.59        -3.55
    106    0.007856      8.42        5.56     -0.26        -3.24
    118    0.009459      8.88        5.91      0.02        -2.95
    130    0.010140      9.35        6.32      0.36        -2.60
    142    0.009801      9.87        6.75      0.72        -2.29
    154    0.008775     10.30        7.12      1.02        -2.02
    166    0.007334     10.60        7.39      1.28        -1.76
    178    0.005711     11.05        7.80      1.66        -1.40
    190    0.004187     11.61        8.32      2.15        -0.93
    202    0.002957     12.04        8.69      2.45        -0.66

At the mean count the four columns are `9.87, 6.75, 0.72, -2.29`; the heuristic values are
`9.64, 6.64, 0.64, -2.36`. The four columns of one run move together, and the run shown
is a high one: over twelve runs of the same size with other seeds the row `R = 142` is
`9.77, 6.65, 0.62, -2.39` on average, with a standard deviation of `0.075` from run to run
(the reviewer's 32 runs: `9.75, 6.63, 0.60, -2.40` and `0.07`). Away from the mean the
ratio changes linearly, by the slope of the density of the count: in the twelve runs the
column `S = R + 2` is `0.30, -0.02, -0.32` on average at `R = 130, 118, 106`.

Two trees of the map `3n + 1` with true fates: `G` = the integers whose orbit passes
through the root, windows `D = [x, x + L)` with `x` uniform among the `K`-digit integers
(`bin/win 1 K L windows 11 file root`, then `src/tree_gap_big.py file`; for `K <= 110`
also `bin/tree_gap`, which does not use the big-integer engine and agrees with it):

    root   L      K       windows   mean [Delta]+/L   mean [-Delta]+/L   sqrt(K) mean |Delta|/L   divided   mean error/L
    7      64     256     100000    0.027012          0.027439           0.8712                   0.4439    0.022974
    7      64     1024    100000    0.015802          0.015790           1.0109                   0.2583    0.013248
    7      64     4096    100000    0.008093          0.008472           1.0602                   0.1374    0.006981
    7      64     16384   25000     0.004278          0.004389           1.1094                   0.0702    0.003648
    7      64     65536   25000     0.002152          0.002224           1.1202                   0.0350    0.001683
    7      256    256     25000     0.021634          0.021967           0.6976                   0.4997    0.011586
    7      256    1024    25000     0.012881          0.012626           0.8162                   0.2964    0.006638
    7      256    4096    25000     0.006693          0.006865           0.8678                   0.1618    0.003481
    7      256    16384   6250      0.003516          0.003286           0.8706                   0.0787    0.001726
    7      256    65536   6250      0.001910          0.001922           0.9810                   0.0434    0.000937
    7      1024   256     6250      0.017295          0.019744           0.5926                   0.5438    0.005694
    7      1024   1024    6250      0.012064          0.011292           0.7474                   0.3386    0.003397
    7      1024   4096    6250      0.005770          0.006440           0.7814                   0.1822    0.001716
    7      1024   16384   1562      0.003118          0.002268           0.6893                   0.0890    0.000813
    7      1024   65536   1562      0.001611          0.001490           0.7940                   0.0467    0.000466
    5      64     256     100000    0.010666          0.010346           0.3362                   0.1747    0.008956
    5      64     1024    100000    0.005966          0.005982           0.3823                   0.0987    0.005048
    5      64     4096    100000    0.003241          0.003337           0.4210                   0.0525    0.002711
    5      64     16384   25000     0.001561          0.001548           0.3980                   0.0256    0.001433
    5      64     65536   25000     0.000687          0.000789           0.3779                   0.0124    0.000607
    5      256    256     25000     0.008544          0.008624           0.2747                   0.2033    0.004616
    5      256    1024    25000     0.004822          0.004812           0.3083                   0.1112    0.002518
    5      256    4096    25000     0.002563          0.002721           0.3382                   0.0605    0.001341
    5      256    16384   6250      0.001440          0.001051           0.3188                   0.0310    0.000736
    5      256    65536   6250      0.000646          0.000787           0.3667                   0.0163    0.000376
    5      1024   256     6250      0.007582          0.007144           0.2356                   0.2301    0.002389
    5      1024   1024    6250      0.003859          0.004282           0.2605                   0.1235    0.001310
    5      1024   4096    6250      0.001956          0.002029           0.2551                   0.0627    0.000608
    5      1024   16384   1562      0.001512          0.000916           0.3107                   0.0301    0.000268
    5      1024   65536   1562      0.000824          0.000543           0.3499                   0.0205    0.000218

For `L = 64`, where the samples are largest, `sqrt(K)` times the mean of `|Delta_G|/L`
stays between 1.06 and 1.12 from `K = 4096` to `65536` for the root 7, and between 0.38
and 0.42 for the root 5; the ratio of the two, 0.36, is close to the ratio 0.38 of the
values of `d (1 - d)`. The rows with fewer windows scatter by up to 15%. `sqrt(K)` times
the proportion of divided windows is also steady (`9.0` for root 7, `L = 64` and
`K >= 4096`). The last column is the mean error of Corollary 50 (b); it halves when `L` is
multiplied by 4, as in the first table of this section, and at `L = 64` it is not small
against `|Delta_G|`.

The dependence on the length, and a band (root 7, other seeds; `bin/win` as above, then
`src/tree_band.py file`). `E+` and `E-` are the means over all windows of
`1[band] [Delta_G]_+/L` and `1[band] [-Delta_G]_+/L`, where the band is for the proportion of
`G` in `D`; the column "in" is the proportion of the windows in the band:

    K      L       windows   sqrt(K) mean |Delta|/L    band [0.4, 0.6]: in, sqrt(K) E+, E-    band [0.49, 0.51]: in, sqrt(K) E+, E-
    256    16      100000    1.224 (0.007)             0.0536   0.122   0.094                 0.01798   0.0428   0.0305
    256    64      100000    0.871 (0.005)             0.0651   0.104   0.079                 0.00508   0.0085   0.0060
    256    256     50000     0.702 (0.005)             0.0728   0.092   0.069                 0.00704   0.0099   0.0057
    256    1024    20000     0.608 (0.007)             0.0747   0.074   0.060                 0.00735   0.0082   0.0048
    256    4096    8000      0.552 (0.009)             0.0789   0.068   0.055                 0.00713   0.0080   0.0056
    256    16384   2000      0.510 (0.017)             0.0815   0.075   0.047                 0.00450   0.0073   0.0023
    1024   16      100000    1.391 (0.011)             0.0303   0.134   0.112                 0.00983   0.0457   0.0354
    1024   64      50000     1.011 (0.011)             0.0378   0.110   0.102                 0.00286   0.0081   0.0079
    1024   256     20000     0.803 (0.013)             0.0396   0.093   0.086                 0.00435   0.0103   0.0085
    1024   1024    8000      0.700 (0.018)             0.0424   0.079   0.084                 0.00462   0.0112   0.0090
    1024   4096    2000      0.661 (0.032)             0.0450   0.077   0.058                 0.00500   0.0083   0.0071
    4096   64      20000     1.068 (0.026)             0.0206   0.128   0.101                 0.00130   0.0083   0.0084
    4096   256     8000      0.819 (0.031)             0.0170   0.068   0.084                 0.00125   0.0053   0.0067
    4096   1024    2000      0.828 (0.056)             0.0210   0.074   0.077                 0.00200   0.0086   0.0028

(Standard errors in brackets. The thin band holds 4 to 57 windows in the rows with 8000
windows or fewer, so its last columns are rough there; at `L = 16` a band of length 1/50
contains the one value `8/16`.) The mean over all windows falls with the length at each
height, by the factors `0.71, 0.81, 0.87, 0.91, 0.92` from one row to the next at
`K = 256`; a power `(log2 L)^{-0.7}` and a positive limit near `0.4` both fit. The reviewer's
independent runs at `K = 256` and `1024` (`1.216, 0.869, 0.690, 0.615, 0.549` and
`1.441, 1.008, 0.822, 0.664`) agree with these. In the band [0.4, 0.6] the two signs
together do not decrease with the height at a fixed length (`0.18, 0.21, 0.23` at
`L = 64`; `0.16, 0.18, 0.15` at `L = 256`; `0.13, 0.16, 0.15` at `L = 1024`), and they decrease
with the length at a fixed height, like `(log2 L)^{-1/2}` at `K = 256`. The proportion of
the windows in that band grows slowly with the length and falls roughly like
`1/sqrt(K)` with the height.

## The levels of a tree and the Syracuse random variables

The main object of Tao's paper is the random variable
`Syrac(Z/3^n Z) = F_n(a) mod 3^n` for `a = Geom(2)^n`. Its point masses are sums over a
level of a tree, with weights that are close to `1/N`. So Theorem 46 bounds the density of
a tree from below by the point masses at its root.

For odd `N >= 1` and `n >= 0` let `v_n(N) = |a^(n)(N)|`, the number of halvings in the
first `n` Syracuse steps of `N`, and

    s_n(N)  =  sum_{k < n} log2( 1 + 1/(3 Syr^k(N)) )  >=  0.

**Proposition 51 (point masses of the Syracuse random variables).** Let `a >= 1` be odd
and `n >= 0`.

(a) `P( Syrac(Z/3^n Z) = a mod 3^n )  =  sum 2^{-v_n(N)}`, the sum over the odd `N >= 1`
with `Syr^n(N) = a`; and for each such `N`, `3^n 2^{-v_n(N)} = (a/N) 2^{-s_n(N)}`.

(b) If `a` is not on a cycle of `Syr`, then

    3^n P( Syrac(Z/3^n Z) = a mod 3^n )  =  a sum_{N in B_n(a)} 2^{-s_n(N)} / N  <=  a W_n(a).

For the root 1,

    3^n P( Syrac(Z/3^n Z) = 1 mod 3^n )  =  sum_{j <= n} (3/4)^{n-j} sum_{N in B_j(1)} 2^{-s_j(N)} / N  <=  sum_{j <= n} (3/4)^{n-j} W_j(1).

*Proof.* (a) The map `N -> a^(n)(N)` is a bijection from the odd `N >= 1` with
`Syr^n(N) = a` onto the tuples `b` of `n` positive integers with `F_n(b) = a mod 3^n`. It
maps into that set, because `Syr^n(N) = Aff_b(N) = 3^n 2^{-|b|} N + F_n(b) = a` reduces to
`F_n(b) = a` modulo `3^n`; and it is injective, because that relation gives
`N = 2^{|b|} (a - F_n(b)) / 3^n`. It is onto, by induction on `n`; for `n = 0` there is
nothing to prove. `F_n(b) = 2^{-b_n} (1 + 3 F_{n-1}(b'))` for `b' = (b_1, ..., b_{n-1})`, so
`F_n(b) = a mod 3^n` holds exactly when `2^{b_n} a = 1 mod 3` and
`F_{n-1}(b') = M mod 3^{n-1}` for `M = (2^{b_n} a - 1)/3`. This `M` is an odd positive
integer with `Syr(M) = a` and valuation `b_n`. By induction there is an odd `N >= 1` with
`a^(n-1)(N) = b'` and `Syr^{n-1}(N) = M`, and then `a^(n)(N) = b` and `Syr^n(N) = a`. The
probability of the tuple `b` is `2^{-|b|}`, which gives the first formula. For the second
multiply the relations `3 Syr^k(N) + 1 = 2^{b_{k+1}} Syr^{k+1}(N)` over `k < n`:
`3^n N 2^{s_n(N)} = 2^{v_n(N)} a`.

(b) If `a` is not on a cycle and `Syr^n(N) = a`, then `Syr^k(N) != a` for `k < n`, so the
`N` of (a) are the members of `B_n(a)`; and `2^{-s} <= 1`. For `a = 1`: `Syr(1) = 1` with
valuation 2, so `Syr^n(N) = 1` exactly when `N` is in `B_j(1)` for some `j <= n`, and
then `v_n(N) = v_j(N) + 2 (n - j)`. ∎

**Corollary 52 (a lower bound for the density of a tree).** For every odd `a` that is
not on a cycle,

    d(P(a))  >=  ( 2 / (a ln(4/3)) )  limsup_n  3^n P( Syrac(Z/3^n Z) = a mod 3^n ),

and

    d_1  >=  ( 1 / (2 ln(4/3)) )  limsup_n  3^n P( Syrac(Z/3^n Z) = 1 mod 3^n ).

*Proof.* Proposition 51 (b) and Theorem 46 (b): `W_n(a) -> (1/2) ln(4/3) d(P(a))`, and
`sum_{j <= n} (3/4)^{n-j} W_j(1) -> 4 * (1/2) ln(4/3) d_1`, because the `W_j(1)` converge. ∎

Remarks.

* The law of `Syrac(Z/3^n Z)` gives the mass 0 to the multiples of 3 and has `2 * 3^{n-1}`
  other points. The corollary says: if `a` is not on a cycle and the point mass at `a`
  stays above `c 3^{-n}` for infinitely many `n`, then the orbits through `a` have density
  at least `2c/(a ln(4/3))`; for `a = 1` the bound is `c/(2 ln(4/3))`, a quarter of that.
  Theorem 20, which rests on T3, describes this law in total variation
  at fine scales with an error that is a negative power of `n`; that says nothing about
  a single point, whose mass is of order `3^{-n}`.
* In the notation of Wirsching's programme, as far as Section 3 of Tavares' preprint
  describes it, `e_n(k, a)` is the number of paths to `a` with `n` steps `(3x + 1)/2` and
  `k` steps `x/2`. A path may begin with halvings, and the halving inside an odd step is
  not counted, so the point mass is `2^{-(n+1)} sum_k e_n(k, a) 2^{-k}`. As I understand
  that description, which I have read only in part, the criterion of the programme asks
  for lower bounds for the single counts. The corollary needs a lower bound for this one
  weighted sum.
* The paper of Pratiher cited in the next section (arXiv:1608.03600v8) derives formally
  from its octave law the approximation
  `d(P(a)) ~ (2/(a ln(4/3))) h(a)`, with `h(a)` "the density of the Syracuse law near
  `a`", approximated by `3^m P(Syrac(Z/3^m Z) = a mod 3^m)`, tests it numerically, and
  says that it cannot hold literally. Corollary 52 is the half of this that is proved:
  with the upper limit of the normalised point masses for `h(a)`, the right side is a
  lower bound. The recursion (7) of that paper (its Proposition 4.2 (c)) is the
  one-step form of Proposition 51 (a); the sum over a level of the tree, the identity
  with `s_n`, the root 1 and the link with `W_n` are not there, as far as I read it. It
  proves that the point mass at `-1 mod 3^k` is at least `(4/3) 2^{-k}`, so the normalised
  point masses are
  not bounded over the residues; at a fixed integer `a` they are bounded, by
  Proposition 51 (b), since `W_n(a)` converges.
* The converse would need the weights `2^{-s}` to stay away from 0 on a fixed part of the
  mass of the level. `s_n(N) <= 0.481 sum_{k<n} 1/Syr^k(N)`, and no bound for this sum
  along an orbit is proved. Measured for the root 1 at the levels 110 to 140, `s` lies
  between `0.086` and `0.328` or below `0.016` on all of the sampled mass (for `s < 1`
  the point `xi(N)` of Theorem 46 is `1 - s`). If `s < 1` on all of the mass of the
  levels and `mu` has no atom at 0, then by Theorem 46 (c) the limit of
  `3^n P(Syrac(Z/3^n Z) = 1 mod 3^n)` exists and equals `int 2^x mu(dx) = Psi(0)`, which is
  `0.495` on the measured data, against the bound `2 ln(4/3) = 0.575` for density one.
  Neither condition is proved.
* Values (`src/check_handoff.py`, check N23, in exact arithmetic for `n <= 4`, and a
  floating-point run up to `n = 11`; the reviewer has them exactly for `n <= 6`):
  `3^n P(Syrac(Z/3^n Z) = a mod 3^n)` for `n = 1, ..., 11` is

      a = 1:   1.000  1.143  0.992  0.928  0.964  0.955  0.860  0.775  0.697  0.637  0.591
      a = 5:   2.000  0.571  0.889  1.354  1.180  0.702  0.625  0.553  0.557  0.553  0.445
      a = 7:   1.000  0.286  0.248  0.367  0.320  0.197  0.188  0.223  0.202  0.181  0.156

  The limits that Theorem 46 and the measured densities allow are at most `0.575`,
  `0.674` and `0.193`. At these `n` the values still move like the level sums of the
  first table of the section "The levels of a tree"; they prove nothing about the limit.

## Visits to an octave

How many points of an orbit lie in `[y, 2y)`? If an orbit moved like the walk of
Theorem 32 all the way down, the answer in the mean would be `1/delta = 2.409` odd points,
and `2/delta = 4.819` points when the even numbers between them are counted; and these
points would be distributed over the residue classes modulo `3^k` like the Syracuse random
variable. Pratiher (arXiv:1608.03600v8, Conjecture 7.1) states the second of these, the
count of all points with its distribution over the classes, as a conjecture and calls it
the octave law. This section proves that the means exist, and that in the limit
`y -> infinity` they are *at least* these values. The proof follows an orbit only
through the steps in which it comes down to the octave for the first time. What it leaves
open is whether orbits come back to the octave from far below.

Let `T(n) = n/2` for even `n` and `T(n) = (3n + 1)/2` for odd `n`. The *T-orbit* of an odd
`N` is `N, T(N), T^2(N), ...`. Its odd members are `N, Syr(N), Syr^2(N), ...`, and between
`Syr^{k-1}(N)` and `Syr^k(N)` it consists of the even numbers `2^m Syr^k(N)`,
`m = a_k - 1, ..., 1`, where `a_k = a_k(N)` is the `k`-th valuation of the orbit of `N`.

Fix `k_0 >= 1` and a residue `r` modulo `3^{k_0}`, and put
`rho(r) = P( Syrac(Z/3^{k_0} Z) = r )`. For real `y >= 1` let `E(y)` be the set of the
integers `e` with `y <= e < 2y` and `e = r mod 3^{k_0}`. For odd `N` let `g_y(N)` be the
number of distinct members of `E(y)` on the T-orbit of `N` (the orbit taken as a set), and
`g_y^odd(N)` the number of distinct odd members of `E(y)` on it. As before, `theta = log2 3` and `delta = 2 - theta`.

**Lemma 53 (sets invariant above a threshold: the size of the block).** Let `N_0 >= 1` and
let `G` be a set of odd positive integers such that, for every odd `N` with `N >= N_0` and
`Syr(N) >= N_0`, `N` is in `G` exactly when `Syr(N)` is. Then `G` has a natural density
`d(G)` among the odd integers, and for every `A >= 2` and every `B >= L_*(A)`

    | d(G)  -  int_0^infinity d_G( [0, 2^{B-x}) ) pi(dx) |  <=  C_A B^{1-A}  +  C N_0 2^{3 (B+1)^{1/8} - B},

with `C_A`, `L_*` and `pi` as in Theorem 32 and an absolute constant `C`.

So the part of `G` below `2^B`, `B = log2 N_0 + b`, determines the density up to
`C_A B^{1-A} + C 2^{3 (B+1)^{1/8} - b}`, which is small as soon as `B` is large and `b` is large
against `(log2 N_0)^{1/8}`. The remark after Theorem 32 has the hypothesis for all
odd `N > N_0`, and the term `C N_0 2^{-B/2}`, which is small only for `B > 2 log2 N_0`.

*Proof.* In the proof of Proposition 30, with the trivial law on `I = [0, 2^L)` and
`m = 1`, let `y` be uniform on the odd integers of `I` and `t` the sum of its first `n`
valuations. If `t` is in `S`, then `t <= beta` and `Syr^k(y) >= 2^{-t} y >= 2^{-beta} y` for
all `k <= n`. So if also `y >= 2^beta N_0`, all of `y, ..., Syr^n(y)` are at least `N_0`, and
`y` is in `G` exactly when `Syr^n(y)` is. The number of odd integers below `2^beta N_0` is
at most `2^{beta-1} N_0 + 1`, and `I` contains at least `2^{L-1} - 1` odd integers, so
`P(y < 2^beta N_0) <= N_0 2^{beta+1-L} = N_0/K` (`K = 2^{L-beta-1}`; the step uses `L >= 3` and
`beta >= 2`, which hold because `K >= 4` and `beta >= n >= 2`). Hence `P(y in G, t in S)`
is within `N_0/K` of `P_1^S(G)`. In the same way, for `y''` uniform on the odd integers of
`3 * 2^{-|c|} I` and the sum `t''` of its first `M'` valuations with `|c| + t''` in `S`: all of
`y'', ..., Syr^{M'}(y'')` are at least `N_0` unless `y'' < 2^{beta-|c|} N_0`, which has
probability at most `N_0/K`; so `P(y'' in G, |c| + t'' in S)` is within `N_0/K` of
`P_2^S(G)`. The parts with the sums outside `S` are bounded as in that proof. So the second
inequality of Proposition 30 holds for `G` with the additional term `2 N_0/K`.

With the parameters of the proof of Corollary 31, `beta = 2n + lambda <= 3n`
(the `lambda` of that proof is at most `n`) and `n = ceil(L^{1/8}) + 1`, so `beta <= 3 L^{1/8} + 6` and, for `L >= L_*`
and the intervals `I = [0, 2^L)` (the only ones that the proof of Theorem 32 uses),

    | d_G(I)  -  sum_{a >= 1} 2^{-a} d_G( 3 * 2^{-a} I ) |  <=  C_A L^{-A}  +  e(L),        e(L) = N_0 2^{3 L^{1/8} + 8 - L}.

Now repeat the proof of Theorem 32. Each step of the walk before `tau` changes the
conditional mean of `f(Lambda_k)` by at most `C_A Lambda_k^{-A} + e(Lambda_k)`, with
`Lambda_k >= B`. `e` decreases on `[1, infinity)`, and the walk visits each interval
`[j, j+1)` at most `C_0` times in the mean, so the terms `e` add up to at most

    C_0 sum_{j >= floor(B)} e(j)  <=  2^8 C_0 N_0 2^{3 (B+1)^{1/8} - B + 1} sum_{i >= 0} 2^{-5i/8}

(for `j >= j_0 >= 1`, `3 j^{1/8} <= 3 j_0^{1/8} + (3/8)(j - j_0)`). The rest of that
proof does not use the invariance. ∎

**Theorem 54 (the octave law, lower half).** For every real `y >= 1` the means

    m(y)  =  lim_{x -> infinity} (2/x) sum_{N odd, N <= x} g_y(N),        m^odd(y)  =  lim_{x -> infinity} (2/x) sum_{N odd, N <= x} g_y^odd(N)

exist, and `m^odd(y)` is the sum of `d(P(a))` over the odd `a` in `E(y)`. As
`y -> infinity`,

    liminf m^odd(y)  >=  rho(r) / delta,        liminf m(y)  >=  2 rho(r) / delta.

Here `1/delta = ln 2 / ln(4/3) = 2.4094`.

*Proof.* The proof is written for `g_y` and `m`; for `g_y^odd` read every sum over `m`
below as its term `m = 0`.

*Step 1: the means exist.* Let `N` be odd with `N >= 2y` and `Syr(N) >= 2y`. The T-orbit of
`N` consists of `N`, of numbers `2^m Syr(N) >= Syr(N)`, and of the T-orbit of `Syr(N)`. So
it has the same members in `[y, 2y)` as the T-orbit of `Syr(N)`, and
`g_y(N) = g_y(Syr(N))`. Hence the set of the odd `N` whose T-orbit contains a given `e` in
`E(y)`, and the sets `G_i = { N : g_y(N) >= i }`, satisfy the hypothesis of Lemma 53 with
`N_0 = 2y`. `g_y` is the sum of the indicator functions of the first kind of set over the
finitely many `e` in `E(y)`, so `m(y)` exists; for odd `e` that set is `P(e)`.

*Step 2: a block just above the octave.* Fix an integer `M >= 1`. Let `lambda = log2 y`,
`b = sqrt(lambda)` and `B = lambda + b`, with `y` so large that `B >= L_*(2)`. Write `E_h`
for the mean over the odd integers of `[0, 2^h)`. Since
`g_y >= min(g_y, M) = sum_{i <= M} 1[G_i]`, Lemma 53 with `A = 2` and `N_0 = 2y` gives

    m(y)  >=  sum_{i <= M} d(G_i)  >=  int_0^{b/2} E_{B-x}[ min(g_y, M) ] pi(dx)  -  M ( C_2 B^{-1} + 2 C 2^{3 (B+1)^{1/8} - b} ).

The last term tends to 0 as `y -> infinity`, and `pi([0, b/2]) -> 1`. So it is enough to
show: there are `eps_1(M) -> 0` (`M -> infinity`) and, for each fixed `M`,
`eps_2(y, M) -> 0` (`y -> infinity`) with

    E_h[ min(g_y, M) ]  >=  2 rho(r)/delta - eps_1(M) - eps_2(y, M)        for all h in [lambda + b/2, lambda + b].        (*)

Then `liminf m(y) >= 2 rho(r)/delta - eps_1(M)` for every `M`, and `M -> infinity` gives the
theorem.

*Step 3: the first `n_0` steps.* Let `n_0 = ceil(6b)`, and let `y` be so large that
`n_0 log2(2h) <= h/8` for all `h >= lambda` (then also `h >= 8` and `n_0 + 2 <= h`, which Steps 3
and 4 use: `2^{|a|+1}` divides `H` for `|a| <= h/2`, and `H >= 2^{h-1}`). For odd `N` let `a = a^(n_0)(N)`,
`s_k = a_1 + ... + a_k`, and let `c(N)` be the number of pairs `(k, m)` with
`k_0 <= k <= n_0`, `0 <= m <= a_k - 1` and `2^m Syr^k(N)` in `E(y)`. These numbers are points
of the T-orbit of `N`. They are distinct unless `Syr^j(N) = Syr^k(N)` for some
`0 <= j < k <= n_0`; call this event `R`. So `min(g_y, M) >= min(c, M) - M 1[R]`.

To have exact residue classes, let `Q = ceil(3h/4)` and `H = 2^Q floor(2^{h-Q})`, so that
`2^h - 2^Q < H <= 2^h`, and let `E^H` and `P^H` refer to a uniform odd `N` in `[0, H)`. There
are `H/2` odd integers in `[0, H)` and at most `2^{h-1} + 1` in `[0, 2^h)`, so for every
function `f >= 0`

    E_h f  >=  (1 - 2^{2-h/4}) E^H f.

For a tuple `a` of `n_0` positive integers with `|a| <= h/2`, the odd `N >= 1` with
`a^(n_0)(N) = a` form one residue class modulo `2^{|a|+1}` (as in the proof of
Corollary 29), and `2^{|a|+1}` divides `H`. So `P^H( a^(n_0)(N) = a ) = 2^{-|a|}` for these
`a`; in particular `P^H( |a^(n_0)(N)| > h/2 ) = P( |Geom(2)^{n_0}| > h/2 )`. This is at most
`(sqrt 2 - 1)^{-n_0} 2^{-h/4} <= 2^{-h/12}`, by Markov's inequality for `2^{|a|/2}` and
`n_0 <= h/8`.

*Step 4: a repeated point is rare.* Suppose `R` occurs with `j < k`, and `|a| <= h/2`. Then
`z = Syr^j(N)` satisfies `Syr^p(z) = z` with `p = k - j`, and the valuations on the way are
`a' = (a_{j+1}, ..., a_k)`. So `z = 3^p 2^{-|a'|} z + F_p(a')`: `z` is determined by `a'`. There
are fewer than `2^{h/2}` tuples of positive integers with sum at most `h/2`, so `z` lies in
a set `Z_h` of fewer than `2^{h/2}` numbers that depends on `h` only. On the other hand, an
odd `w` has at most `log2(3X + 1)` preimages under `Syr` below `X` (they are the integers
`(2^i w - 1)/3`), and `Syr^i(N) < 2^i N`. So for every `z` and `j <= n_0` there are at most
`(h + j + 2)^j <= (2h)^{n_0}` odd `N < 2^h` with `Syr^j(N) = z`. Together,

    P^H(R)  <=  2^{-h/12}  +  n_0 2^{h/2} (2h)^{n_0} (2/H)  <=  2^{-h/12} + n_0 2^{2 - 3h/8}.

*Step 5: independent valuations.* Let `(a, u)` consist of `a = Geom(2)^{n_0}` and an
independent `u`, uniform on `(0, 1)`, and let `c~(a, u)` be the number of pairs `(k, m)`
with `k_0 <= k <= n_0`, `0 <= m <= a_k - 1`,

    2^m F_{k_0}(a_{k-k_0+1}, ..., a_k) = r mod 3^{k_0}        and        y  <=  2^m 3^k 2^{-s_k} u H  <  2y.

Claim: `E^H[ min(c, M) ] >= E[ min(c~, M) ] - 12 h 2^{-h/2} - M 2^{-h/12}`.

Let `N` be uniform on the odd integers of `[0, H)` and `a = a^(n_0)(N)`. On the event
`|a| <= h/2` write `N = N_a + 2^{|a|+1} i` with `0 < N_a < 2^{|a|+1}` and
`0 <= i < H 2^{-|a|-1}`, and put `u = (i + U') 2^{|a|+1}/H` with an independent `U'`,
uniform on `(0, 1)`. By Step 3, on this event the pair `(a, u)` has the law of the pair
above, restricted to `|a| <= h/2`; and `|N - uH| < 2^{|a|+1}`. For a pair `(k, m)`,

    2^m Syr^k(N)  =  2^m 3^k 2^{-s_k} N  +  2^m F_k(a_1, ..., a_k),        0 < F_k < (3/2)^k,

and by the identity (2) the residue of `2^m Syr^k(N)` modulo `3^{k_0}` is that of
`2^m F_{k_0}(a_{k-k_0+1}, ..., a_k)`. So the pair counts in `c(N)` and not in `c~(a, u)`, or
the other way round, only if `x = 2^m 3^k 2^{-s_k} u H` is within
`D = 2^m 3^k 2^{-s_k} 2^{|a|+1} + 2^m (3/2)^k` of `y` or of `2y`. Given `a`, `x` is uniform on
an interval of length `l = 2^m 3^k 2^{-s_k} H`, so this has probability at most
`4D/l <= 12 * 2^{|a|}/H <= 24 * 2^{-h/2}`. There are at most `|a| <= h/2` pairs. This gives
the claim; the term `M 2^{-h/12}` is for the event `|a| > h/2`.

Steps 3 to 5 together:

    E_h[ min(g_y, M) ]  >=  (1 - 2^{2-h/4}) ( E[ min(c~, M) ] - 12 h 2^{-h/2} - 2M 2^{-h/12} - M n_0 2^{2-3h/8} ).

*Step 6: the model, large counts.* Let `h' = log2 H`, so `h - 1 < h' <= h`, and
`zeta = -log2 u`, so `P(zeta > x) = 2^{-x}` for `x >= 0`. The second condition on a pair reads
`lambda <= m + k theta - s_k + h' - zeta < lambda + 1`. Continue `a` to an infinite sequence of
independent geometric variables, and list all pairs `(k, m)`, `k >= 1`,
`0 <= m <= a_k - 1`, with `k` increasing and, for each `k`, `m` decreasing. Let
`W_1, W_2, ...` be the numbers `m + k theta - s_k + h' - zeta` in this order. Then
`W_1 = h' - zeta + theta - 1`, and `W_{i+1} - W_i` is `-1` when the `i`-th pair has `m >= 1` and
`theta - 1` when it has `m = 0`. Because the geometric law has no memory, the second case has
probability `1/2` given `W_1, ..., W_i`. So `W` is a random walk with independent steps
`-1` and `theta - 1`, each with probability `1/2`; this is the walk of the T-orbit in the
logarithmic scale. Let `V` be the number of `i` with `lambda <= W_i < lambda + 1`; then
`c~ <= V`.

The steps have the mean `-delta/2 < 0`, so the walk tends to `-infinity`, its maximum is
finite, and `p_1 = P( no partial sum of the steps is positive ) > 0` (if the maximum is at
most `x` with positive probability, put `ceil(x)` steps `-1` in front). At a visit of
`[lambda, lambda + 1)` the next step is `-1` with probability `1/2`; it takes the walk below
`lambda`, and with probability `p_1` it never rises above that point again. So after each
visit there is no further visit with probability at least `p_1/2`, and
`P(V >= i + 1) <= (1 - p_1/2)^i`. Hence

    E[ min(c~, M) ]  >=  E c~  -  E[ V ; V > M ]  >=  E c~  -  eps_1(M),        eps_1(M) = sum_{i > M} i (1 - p_1/2)^{i-1},

and `eps_1` does not depend on `y` or `h`.

*Step 7: the model, the mean.* For a pair `(k, m)` put `j = k - k_0` and
`q = (a_{j+1}, ..., a_{j+k_0})`. Then `s_k = s_j + |q|`, and `s_j`, `q` and `zeta` are
independent. With `S_j = s_j - j theta`,

    E c~  =  sum_q 2^{-|q|} sum_{m < q_{k_0}} 1[ 2^m F_{k_0}(q) = r mod 3^{k_0} ]  sum_{j=0}^{n_0-k_0} P( ell - 1 < S_j + zeta <= ell ),        ell = ell(q, m) = h' - lambda + k_0 theta - |q| + m,

the first sum over the tuples `q` of `k_0` positive integers. We have
`P( ell - 1 < S_j + zeta <= ell ) = E w(ell - S_j) = sum_s p_j(s) w(ell + j theta - s)` with

    w(x)  =  P( x - 1 < zeta <= x )  =  2^{-max(x-1, 0)} - 2^{-max(x, 0)},        sum_{t in Z} w(x + t) = 1 for every x.

Claim: for every `eps > 0` there is `ell_eps` such that

    sum_{j=0}^{n} E w(ell - S_j)  >=  1/delta - eps        for all real ell >= ell_eps and all n >= 5 ell.

Let `M_1 >= 1` be an integer and `T_1 >= 1`. By the local limit theorem, as in Step 2 of the
proof of Theorem 47, `rho_j = sup_s | sqrt(j) p_j(s) - (4 pi)^{-1/2} exp( -(s - 2j)^2/(4j) ) |`
tends to 0. For the `s` with `0 < ell + j theta - s <= M_1`, `s - 2j` differs from
`ell - j delta` by at most `M_1`, and `x -> exp(-x^2/(4j))` has a derivative of absolute value
at most `j^{-1/2}`; the values `w(ell + j theta - s)` for these `s` add up to at least
`1 - 2^{1-M_1}` and at most 1. So, with
`phi~_j(ell) = (4 pi j)^{-1/2} exp( -(ell - j delta)^2/(4j) )`,

    E w(ell - S_j)  >=  (1 - 2^{1-M_1}) phi~_j(ell)  -  (rho_j + M_1 j^{-1/2}) j^{-1/2}.

Sum this over the `j` with `|j - ell/delta| <= T_1 sqrt(ell)`. For large `ell` these `j` are
between `2 ell` and `5 ell`, there are at most `2 T_1 sqrt(ell) + 1` of them, and so the last
terms add up to `o(1)` as `ell -> infinity`. With `j = ell/delta + v sqrt(ell)`,
`sqrt(ell) phi~_j(ell) -> (delta/(4 pi))^{1/2} exp( -delta^3 v^2/4 )` uniformly in `|v| <= T_1`, so

    sum_{|j - ell/delta| <= T_1 sqrt(ell)} phi~_j(ell)  ->  (1/delta) P( |X| <= T_1 sqrt(delta^3/2) )

for a standard normal `X`. `M_1` and `T_1` are arbitrary. This proves the claim.

Now fix a finite set of pairs `(q, m)`. For `h` in `[lambda + b/2, lambda + b]`,
`ell(q, m)` lies between `b/2 - 1 - |q|` and `b + k_0 theta + m`, and `n_0 - k_0 >= 5 ell(q, m)`
when `y` is large. All terms of `E c~` are nonnegative. So, by the claim, uniformly in
these `h`,

    liminf_{y -> infinity} E c~  >=  (1/delta) sum_{(q, m) in the set} 2^{-|q|} 1[ m < q_{k_0}, 2^m F_{k_0}(q) = r mod 3^{k_0} ].

Every term of `F_{k_0}(q)` contains the factor `2^{-q_{k_0}}`, so for `m < q_{k_0}`,
`2^m F_{k_0}(q) = F_{k_0}(q_1, ..., q_{k_0 - 1}, q_{k_0} - m)`; and given `q_{k_0} > m`, the
tuple `(q_1, ..., q_{k_0} - m)` is `Geom(2)^{k_0}` again. So the sum over all pairs is

    sum_{m >= 0} P( q_{k_0} > m,  2^m F_{k_0}(q) = r mod 3^{k_0} )  =  sum_{m >= 0} 2^{-m} rho(r)  =  2 rho(r)

(here `q = Geom(2)^{k_0}`), and its term `m = 0` is `rho(r)`. With Steps 5 and 6 this proves
(*). ∎

**Corollary 55.** (a) *All classes together.* As `y -> infinity`,

    liminf sum_{a odd, y <= a < 2y} d(P(a))  >=  1/delta  =  2.4094...:

the mean of `d(P(a))` over the odd `a` of `[y, 2y)` is at least `(4.819 - o(1))/y`.

(b) *Harmonic mass.* For odd `a` let `W_j(a)` be the sum of `1/N` over the level `j` of the
tree of `a`. Then for every `y`

    lim_{j -> infinity} sum_{a in E(y), a odd} W_j(a)  =  (1/2) ln(4/3) m^odd(y),        liminf_{y -> infinity} of this  >=  (ln 2 / 2) rho(r).

The odd members of `E(y)` themselves have the harmonic mass
`sum 1/a -> (ln 2 / 2) 3^{-k_0}`.

(c) *The conjecture of Pratiher.* Let `V_{k,r}(y; N)` be the mean over the integers
`n <= N` of the number of points of the T-orbit of `n` that lie in `[y, 2y)` and in the
class `r` modulo `3^k`. Then `V_{k,r}(y; N)` converges as `N -> infinity`, for every `y`, and

    liminf_{y -> infinity} lim_{N -> infinity} V_{k,r}(y; N)  >=  ( 2 ln 2 / ln(4/3) ) P( Syrac(Z/3^k Z) = r ).

Conjecture 7.1 of arXiv:1608.03600v8 asserts that the limit in `y` exists and equals the
right side, for the lower and for the upper limit in `N` (these two coincide, by this
corollary).

*Proof.* (a) Take `k_0 = 1` and add the classes 1 and 2 modulo 3; the trees of the
multiples of 3 have one member. (b) Theorem 46 (b) for each `a`, and
`(1/2) ln(4/3) / delta = (ln 2)/2`; the odd members of `E(y)` form an arithmetic progression
with difference `2 * 3^{k_0}`. (c) Let `n = 2^v N'` with `N'` odd. The T-orbit of `n` is
`2^v N', ..., 2 N'` followed by the T-orbit of `N'`. The first part has at most one point in
`[y, 2y)`, and none unless `N' < y`; at most `(y + 1)(log2 N + 1)` integers `n <= N` have an
odd part below `y`. So `V_{k,r}(y; N)` differs by at most `(y + 1)(log2 N + 1)/N` from the mean of
`g_y(N')` over `n <= N`, which is `sum_v (1/N) sum_{N' odd, N' <= N/2^v} g_y(N')` and tends to
`sum_v 2^{-v-1} m(y) = m(y)` (`g_y` is bounded for fixed `y`). ∎

Remarks.

* *What is not proved.* The opposite inequality. In the model the mean of the count of the
  first `n_0` steps tends to `2 rho(r)/delta` exactly (the renewal theorem; only the lower
  bound is needed and proved above), and by Lemma 53 the truncated mean
  `sum_{i <= M} d(G_i)` is equal to `int E_{B-x}[ min(g_y, M) ] pi(dx)` up to `o(1)`. So what
  the octave law asserts beyond Theorem 54 is, for the counts cut off at `M`, that the
  points of the octave that an orbit visits *after* its first `n_0` steps do not count in
  the mean; and for the means themselves, in addition, that `sum_{i > M} d(G_i)` tends to 0
  as `M -> infinity` uniformly in `y`.
  After `n_0 = ceil(6b)` steps an orbit from the block is below `y 2^{-b/2}` except with a
  probability that tends to 0 (by Step 3 and Chebyshev's inequality; this is carried out in
  Step 4 of the proof of Theorem 58). So the first assertion is about the returns of an
  orbit to an octave from far below it. The next section shows that it is true exactly
  when the unbounded orbits have density zero.
* *Read with (b):* the odd integers whose orbit arrives at a point of the octave at the
  step `j`, for the first time at that point, carry, as `j -> infinity` and then
  `y -> infinity`, at least the harmonic mass `(ln 2)/2` of the odd integers of the octave: no mass is lost on the way up the tree. In the class `r` it
  is at least the share `rho(r)` of the Syracuse law, in place of the share `3^{-k_0}` of
  the class. That no mass is created is the octave law.
* Theorem 54 says nothing about a single tree. Corollary 52 bounds a single `d(P(a))` from
  below by point masses of `Syrac(Z/3^n Z)`; to obtain Theorem 54 from it one would need
  these point masses on the integers of `[y, 2y)` for `3^n` far above `y`, which the
  mixing theorems do not give.
* *Measured* (`src/octave.py 2000000 2`: `2 * 10^6` random starts for each octave, followed
  to 1). Mean number of odd points per start in the octave: `2.3940` for `[2^20, 2^21)`,
  `2.4093` for `[2^30, 2^31)`, `2.4100` for `[2^45, 2^46)`, against `1/delta = 2.4094`; of all
  points: `4.7869`, `4.8180`, `4.8204`, against `2/delta = 4.8188`. The sampling error is about
  `0.002` and `0.003`. By class modulo 9, for `[2^45, 2^46)`:

      class modulo 9         1        2        4        5        7        8
      odd points           0.3054   0.6124   0.4205   0.1529   0.0764   0.8425
      rho(r)/delta         0.3060   0.6119   0.4207   0.1530   0.0765   0.8414
      all points           0.6112   1.2249   0.8409   0.3058   0.1530   1.6847
      2 rho(r)/delta       0.6119   1.2238   0.8414   0.3060   0.1530   1.6828

  (`rho` modulo 9 is `8/63, 16/63, 11/63, 4/63, 2/63, 22/63`.) The standard errors of the
  entries, estimated from a separate run, are `0.0002` to `0.0009` for the odd points and
  `0.0003` to `0.0015` for all points, larger for the larger classes. The differences in
  the table are at most `0.0019`, and none is more than about 1.5 standard errors of its
  entry. At `2^20` the totals are below the model values by 0.65%, eight and eleven times
  the sampling error (the reviewer's independent sample of the same size has `2.3919` and
  `4.7835`), so the deficit at that height is real. It does not conflict with Theorem 54,
  which is about the lower limit as `y -> infinity`; at `2^30` and `2^45` no difference is
  visible. The count of the odd points that an orbit visits before it first falls below
  `y` is `1.000, 1.000, 0.999` per start in the three octaves; in the model its mean is
  exactly 1. The other `1.41` are visits after a fall below `y`, and in the model they
  come from just below.

## The upper half of the octave law and the unbounded orbits

Theorem 54 leaves open whether orbits come back to an octave from far below. This section
says what that question is. An orbit that is unbounded comes back to every octave above its
start, and it is shown here that, in the limit, no other orbits come back. So for the count
of all points cut off at a fixed `M` the mean is in the limit between `2/delta + d(D) - eps_3(M)`
and `2/delta + M d(D)`, where `d(D)` is the density of the unbounded orbits (for one residue
class it is at most `2 rho(r)/delta + M d(D)`); and the means of the cut-off counts are within
`eps_1(M)` of the values of the octave law exactly when that density is zero.

Let `D` be the set of the odd `N` whose orbit is unbounded. An orbit is bounded exactly when
it ends in a cycle. `D` is invariant, so it has a natural density `d(D)` by Theorem 32. The
Collatz conjecture implies that `D` is empty. As far as I know it is not known whether
`d(D) = 0`, nor whether `d(D) < 1`: that almost all orbits attain almost bounded values
(Tao) does not make them bounded.

The notation is that of the last section: `k_0`, `r`, `rho(r)`, `E(y)`, `g_y`,
`lambda = log2 y`, and `G_i = G_i(y) = { N : g_y(N) >= i }`. Let also `g*_y(N)` be the number
of the distinct points of the T-orbit of `N` in `[y, 2y)`, without a condition on the residue, and
`G*_i = { N : g*_y(N) >= i }`, `m*(y)` the mean of `g*_y`. By Step 1 of the proof of
Theorem 54 these sets have natural densities, and `sum_{i <= M} d(G_i)` is the mean of
`min(g_y, M)` over the odd integers: the limit of `(2/x) sum_{N odd, N <= x} min(g_y(N), M)`.

**Lemma 56 (the proportion in a block is bounded by the density).** Let `G` and `N_0` be as
in Lemma 53. Then for every `A >= 2` and every `B >= max(L_*(A), 3)`

    d_G( [0, 2^{B-1}) )  <=  C_3 ( d(G)  +  C_A B^{1-A}  +  C N_0 2^{3 (B+1)^{1/8} - B} ),        C_3 = 3 / pi([0, 1]).

*Proof.* The number of odd integers in `[0, X)` lies between `(X - 1)/2` and `(X + 1)/2`.
For `0 <= x <= 1` the block `[0, 2^{B-x})` contains `[0, 2^{B-1})`, so

    d_G( [0, 2^{B-x}) )  >=  #( G ∩ [0, 2^{B-1}) ) / ( (2^B + 1)/2 )  >=  d_G( [0, 2^{B-1}) ) (2^{B-1} - 1)/(2^B + 1)  >=  (1/3) d_G( [0, 2^{B-1}) )

for `B >= 3`. Hence `int_0^infinity d_G([0, 2^{B-x})) pi(dx) >= (pi([0,1])/3) d_G([0, 2^{B-1}))`, and
Lemma 53 bounds the integral by `d(G)` plus the two error terms. `pi([0, 1])` is positive
because `pi` has the density `P(H > x)/E H` and `P(H > 1) >= P(a_1 >= 3) = 1/4`. ∎

**Lemma 57 (sets invariant below a threshold).** Let `N_1 >= 2`, `l_1 = log2 N_1` and
`L_1 = l_1 - l_1^{1/8} - 3`. Let `G` be a set of odd positive integers such that, for every
odd `N` with `(3N + 1)/2 < N_1`, `N` is in `G` exactly when `Syr(N)` is. Put
`f(L) = d_G([0, 2^L))`. Then for every `A >= 2`, every `B_0 >= L_*(A)`, every integer `J >= 0`
and every `h` with `B_0 <= h <= L_1`,

    f(h)  <=  2^{h - L_1}  +  sup_{B_0 - J <= L < B_0} f(L)  +  C_0 2^{-J}  +  C'_A B_0^{1-A},

with the constants `C_0` and `C'_A` of the proof of Theorem 32.

In words: a set that is carried along by the map below `N_1` has, in a block far below
`N_1`, at most the proportion that it has in the blocks near a much lower height `B_0`,
apart from the probability `2^{h - L_1}` of a climb to the threshold.

*Proof.* *The relation of Corollary 31 holds for `G` below `L_1`.* For odd `x`,
`Syr(x) + 1 <= (3x + 1)/2 + 1 = (3/2)(x + 1)`, so `Syr^j(x) + 1 <= (3/2)^j (x + 1)` and
`(3 Syr^j(x) + 1)/2 < (3/2)^{j+1} (x + 1)`. Let `L_*(A) <= L <= L_1`, `I = [0, 2^L)` and take the
parameters of the proof of Corollary 31: `M' = ceil(L^{1/8})`, `n = M' + 1`, `m = 1`. Then
`n log2(3/2) + L + 1 <= 0.585 (l_1^{1/8} + 2) + L + 1 <= l_1`, hence
`(3/2)^n (2^L + 1) <= (3/2)^n 2^{L+1} <= N_1`. So for an odd `y` in `I` and `j < n`,
`(3 Syr^j(y) + 1)/2 < N_1`, and `y` is in `G` exactly when `Syr^n(y)` is. An odd `y''` in
`3 * 2^{-a} I` has `y'' + 1 <= (3/2)(2^L + 1)`, so `(3 Syr^j(y'') + 1)/2 < N_1` for `j < M'`,
and `y''` is in `G` exactly when `Syr^{M'}(y'')` is. These two facts are all that the proof
of Proposition 30 uses of the invariance. Hence, as in Corollary 31,

    | f(L)  -  sum_{a >= 1} 2^{-a} f(L + theta - a) |  <=  C_A L^{-A}        for L_*(A) <= L <= L_1.

*The walk.* Let `Lambda_0 = h`, `Lambda_{k+1} = Lambda_k + theta - a_{k+1}` with independent
geometric `a_k`, and let `tau` be the first `k` with `Lambda_k < B_0` or `Lambda_k > L_1`. It
is finite almost surely. For `k < tau` the relation applies at `Lambda_k`, and the walk
visits each interval of length 1 at most `C_0` times in the mean, so as in the proof of
Theorem 32

    | f(h) - E f(Lambda_tau) |  <=  C_A C_0 sum_{j >= floor(B_0)} j^{-A}  <=  C'_A B_0^{1-A}.

*The end of the walk.* `E 2^{theta - a} = 3 sum_{a >= 1} 4^{-a} = 1`, so `2^{Lambda_k - h}` is a
nonnegative martingale that starts at 1, and by the maximal inequality
`P( Lambda_k > L_1 for some k ) <= 2^{h - L_1}`. If the walk ends below `B_0 - J` at the step
`k`, then `Lambda_{k-1} >= B_0` and `a_k > Lambda_{k-1} - B_0 + J + theta`. For `Lambda_{k-1}` in
`[B_0 + i, B_0 + i + 1)` this requires `a_k >= i + J + 2`, which has probability
`2^{-i-J-1}` and is independent of the walk up to `k - 1`. Summing over the visits,
`P( Lambda_tau < B_0 - J ) <= C_0 sum_{i >= 0} 2^{-i-J-1} = C_0 2^{-J}`. In the remaining case
`B_0 - J <= Lambda_tau < B_0`. Since `0 <= f <= 1`, this gives the bound for
`E f(Lambda_tau)`. ∎

**Theorem 58 (the octave law up to the unbounded orbits).** For every integer `M >= 1`, as
`y -> infinity`,

    (a)    limsup sum_{i <= M} d(G_i(y))   <=  2 rho(r)/delta + M d(D),        limsup sum_{i <= M} d(G*_i(y))  <=  2/delta + M d(D);

    (b)    liminf sum_{i <= M} d(G*_i(y))  >=  2/delta + d(D) - eps_3(M),

where `eps_3(M) -> 0` as `M -> infinity` and `eps_3` does not depend on anything else. In
particular `liminf m*(y) >= 2/delta + d(D)`.

Theorem 54 gives `liminf sum_{i <= M} d(G_i(y)) >= 2 rho(r)/delta - eps_1(M)` (this is what
its proof shows). So the mean of the count cut off at `M` is between
`2 rho(r)/delta - eps_1(M)` and `2 rho(r)/delta + M d(D)` in the limit.

*Proof.* Let `b = sqrt(lambda)`, `B = lambda + b` and `n_0 = ceil(6b)` as in the proof of
Theorem 54, and `c`, `c~`, `H`, `h'`, `E^H`, `P^H`, the event `R` as there. `P_h` and `E_h` refer
to a uniform odd `N` in `[0, 2^h)`. All statements with "tends to 0" are for
`y -> infinity`, uniformly in `h` in `[lambda + b/2, lambda + b]`. Three facts from Steps 3 to 5
of that proof are used:

  (F1) the odd `N < H` are a proportion at least `1 - 2^{2-h/4}` of the odd integers of
       `[0, 2^h)`, so `E_h f <= E^H f + M 2^{2-h/4}` for `0 <= f <= M`;
  (F2) for a set `S` of tuples `a` of `n_0` positive integers with `|a| <= h/2`,
       `P^H( a^(n_0)(N) in S ) = P( Geom(2)^{n_0} in S )`, and
       `P^H( |a^(n_0)(N)| > h/2 ) <= 2^{-h/12}`;
  (F3) on the event `|a^(n_0)(N)| <= h/2`, `N` is coupled with a pair `(a, u)` of the model
       in such a way that the expected number of pairs `(k, m)` that count in one of
       `c(N)`, `c~(a, u)` and not in the other is at most `12 h 2^{-h/2}`.

*(a), Step 1: a block.* Lemma 53 with `A = 2` and `N_0 = 2y`, summed over `i <= M`, gives

    sum_{i <= M} d(G_i)  <=  int_0^{b/2} E_{B-x}[ min(g_y, M) ] pi(dx)  +  M pi( (b/2, infinity) )  +  M ( C_2 B^{-1} + 2 C 2^{3 (B+1)^{1/8} - b} ).

So it is enough to show `E_h[ min(g_y, M) ] <= 2 rho(r)/delta + M P_h(D) + o(1)`; for
`P_h(D) = d_D([0, 2^h))` tends to `d(D)`, because `D` has a natural density.

*Step 2: three parts of the orbit.* For odd `N` let `early(N) = 1` if `N` or one of the
numbers `2^m Syr^k(N)`, `1 <= k < k_0`, `0 <= m < a_k`, lies in `[y, 2y)`, and `late(N) = 1` if
the T-orbit of `N` has a point in `[y, 2y)` after the point `Syr^{n_0}(N)`; otherwise these
are 0. If both are 0, every point of the T-orbit in `E(y)` is one of the numbers counted by
`c(N)`. So

    min(g_y, M)  <=  min(c, M)  +  M early  +  M late.

`early = 1` requires `N < 2y` or `Syr^k(N) < 2y` for some `k < k_0`, and then
`N < 2^{s_k + 1} y`. So `early = 1` requires `s_{k_0} > b/4` or `N < 2^{b/4 + 1} y`. By (F1)
and (F2) the first has probability at most
`P( |Geom(2)^{k_0}| > b/4 ) + 2^{-h/12} + 2^{2-h/4}`, and the second at most `2^{3 - b/4}`.
So `P_h(early = 1)` tends to 0.

*Step 3: the first `n_0` steps.* By (F1), (F2) and (F3),

    E_h[ min(c, M) ]  <=  E^H[ c ; |a| <= h/2 ] + M 2^{-h/12} + M 2^{2-h/4}  <=  E c~ + 12 h 2^{-h/2} + M 2^{-h/12} + M 2^{2-h/4}.

For the model, by Step 7 of the proof of Theorem 54,

    E c~  <=  sum_q 2^{-|q|} sum_{m < q_{k_0}} 1[ 2^m F_{k_0}(q) = r mod 3^{k_0} ]  ren( ell(q, m) ),        ren(x) = sum_{j >= 0} E w(x - S_j).

`S_j` is a random walk whose steps `a - theta` have the mean `delta > 0` and are not contained
in a lattice, and `0 <= w(x) <= 2^{1-x}` for `x > 0`, `w(x) = 0` for `x <= 0`, `int w = 1`. The
expected number of `j` with `S_j` in a given interval of length 1 is at most `C_0`, so
`ren(x) <= sum_{i >= 0} 2^{1-i} C_0 = 4 C_0` for all real `x`. By the renewal theorem for a
random walk with positive mean (Feller, An Introduction to Probability Theory and Its
Applications, vol. II, Section XI.9: the expected number of `j` with `S_j` in `[t, t + l)`
tends to `l/delta` as `t -> infinity`), and because `w` is continuous and bounded by a
decreasing integrable function, `ren(x) -> (1/delta) int w = 1/delta` as `x -> infinity`.
For every fixed `(q, m)`, `ell(q, m) >= b/2 - 1 - |q|` tends to infinity. By dominated
convergence, and by the last display of the proof of Theorem 54,

    limsup E c~  <=  (1/delta) sum_{m >= 0} P( q_{k_0} > m, 2^m F_{k_0}(q) = r mod 3^{k_0} )  =  2 rho(r)/delta.

*Step 4: after the first `n_0` steps.* Let `z = y 2^{-b/2}`, and let `A(z, y)` be the set of
the odd `N` whose T-orbit has a point below `z` and, later, a point `>= y`. If
`late(N) = 1`, then `Syr^{n_0}(N) >= z` or `N` is in `A(z, y)`. So

    P_h( late = 1 )  <=  P_h( Syr^{n_0}(N) >= z )  +  P_h( D )  +  P_h( A(z, y) \ D ),

and it remains to show that the first and the third term tend to 0.

*The first term.* `Syr^{n_0}(N) < 3^{n_0} 2^{h - |a|} + (3/2)^{n_0}`, and `(3/2)^{n_0} < z/2` for
large `y`. Since `h - log2 z <= 3b/2 <= n_0/4`, `Syr^{n_0}(N) >= z` requires
`|a| < n_0 (theta + 1/4) + 1`. This bound is below `h/2`, so by (F1) and (F2) the probability is
at most `2^{2-h/4} + P( |Geom(2)^{n_0}| < n_0 (theta + 1/4) + 1 )`. The sum has the mean `2 n_0`
and the variance `2 n_0`, and `2 - theta - 1/4 > 0.16`; by Chebyshev's inequality the
probability is at most `2 n_0 / (0.16 n_0 - 1)^2`, which tends to 0.

*The third term.* Put `A* = A(z, y) \ D`. If `N >= z` and `Syr(N) >= z`, the points of the
T-orbit of `N` before `Syr(N)` are `N >= z` and numbers `2^m Syr(N) >= Syr(N) >= z`; none of
them is below `z`, so `N` is in `A(z, y)` exactly when `Syr(N)` is. `D` is invariant. So `A*` satisfies the hypothesis of Lemma 53 with
`N_0 = z`. By Lemma 56 with `A = 2` and `B = h + 1`,

    P_h( A* )  <=  C_3 ( d(A*) + C_2 (h+1)^{-1} + C 2^{3 (h+2)^{1/8} - b - 1} )

(`z 2^{-h} <= 2^{-b}`), and by Lemma 53 with `A = 2` and `B_1 = log2 z + b/8 = lambda - 3b/8`,

    d(A*)  <=  int_0^infinity d_{A*}( [0, 2^{B_1 - x}) ) pi(dx)  +  C_2 B_1^{-1}  +  C 2^{3 (B_1 + 1)^{1/8} - b/8}.

A member of `A*` below `y` belongs to the set `U*` of the odd `N` outside `D` whose T-orbit
has a point `>= y`. So with `f(L) = d_{U*}([0, 2^L))` the integral is at most
`sup_{B_1 - b <= L <= B_1} f(L) + pi( (b, infinity) )`.

`U*` satisfies the hypothesis of Lemma 57 with `N_1 = y`: if `(3N + 1)/2 < y`, the points of
the T-orbit of `N` before `Syr(N)` are below `y`, so that orbit has a point `>= y` exactly
when the orbit of `Syr(N)` has one. Fix `B_0 >= L_*(2)`, and let `Y(B_0)` be the largest
number on the T-orbits of the odd `N < 2^{B_0}` that have a bounded orbit. For `y > Y(B_0)`,
`U*` has no member below `2^{B_0}`, so `f(L) = 0` for `L <= B_0`. Here `l_1 = lambda` and
`L_1 = lambda - lambda^{1/8} - 3`. For large `y` the `L` in `[B_1 - b, B_1]` satisfy
`B_0 <= L <= L_1` and `L - L_1 <= -3b/8 + lambda^{1/8} + 3`, and Lemma 57 with `A = 2` and
`J = floor(B_0/2)` gives

    f(L)  <=  2^{-3b/8 + lambda^{1/8} + 3}  +  C_0 2^{1 - B_0/2}  +  C'_2 B_0^{-1}.

So `limsup_{y -> infinity} sup_L f(L) <= C_0 2^{1 - B_0/2} + C'_2 B_0^{-1}` for every `B_0`:
`sup_L f(L)` tends to 0. Hence `d(A*)` tends to 0, and so does `P_h(A*)`.

Steps 2 to 4 give `E_h[ min(g_y, M) ] <= 2 rho(r)/delta + M P_h(D) + o(1)`. For `g*_y` the proof
is the same with `k_0 = 1` and the two classes `r = 1, 2` modulo 3 together: a point
`2^m Syr^k(N)` with `k >= 1` is not divisible by 3, the count of the first `n_0` steps is
the sum of the counts `c` of the two classes, and the two limits `2 rho(r)/delta` add up to
`2/delta`.

*(b).* Let `c_1`, `c_2` be the counts `c` for `k_0 = 1` and the classes 1 and 2 modulo 3,
and `c* = c_1 + c_2`. Let `N` be in `D` with `Syr^{n_0}(N) < y`. The orbit of `N` has no
repeated point, so the `c*(N)` numbers counted are distinct points of the T-orbit, up to
the point `Syr^{n_0}(N)`. After that point the T-orbit is unbounded; let `v` be its first
point `>= y`. The point before `v` is some `u < y`, and `v <= (3u + 1)/2 < 2y`. So `v` is a
further point in `[y, 2y)`, and `g*_y(N) >= c*(N) + 1`. For every odd `N`,
`min(g*_y, M) >= min(c*, M) - M 1[R]`. With `M_2 = floor(M/2)` and
`min(c_1 + c_2, M) >= min(c_1, M_2) + min(c_2, M_2)`,

    min(g*_y, M)  >=  min(c_1, M_2) + min(c_2, M_2)  +  1[ N in D, Syr^{n_0}(N) < y ]  -  1[ c* >= M ]  -  M 1[R].

Now take `E_h`. By Steps 3 and 5 to 7 of the proof of Theorem 54,
`E_h[ min(c_r, M_2) ] >= 2 rho(r)/delta - eps_1(M_2) - o(1)`, and `rho(1) + rho(2) = 1`. (For
`M = 1`, where `M_2 = 0` is outside the range `M >= 1` of that proof, this is trivial: the left
side is 0 and `eps_1(0) = 4/p_1^2 >= 4 > 2 rho(r)/delta`, because `rho(r) <= 2/3`.) By (F1) to
(F3) and Step 6 there, `P_h( c* >= M ) <= P( V >= M ) + o(1) <= (1 - p_1/2)^{M-1} + o(1)`. By
(F1) and Step 4 there, `P_h(R)` tends to 0. As in Step 4 above, with `y` in place of `z`,
`Syr^{n_0}(N) >= y` requires `|a| < n_0 (theta + 1/6) + 1` and has a probability that tends to
0. And `P_h(D)` tends to `d(D)`. So

    E_h[ min(g*_y, M) ]  >=  2/delta + d(D) - eps_3(M) - o(1),        eps_3(M) = 2 eps_1( floor(M/2) ) + (1 - p_1/2)^{M-1}.

By Lemma 53, as in Step 2 of the proof of Theorem 54,
`sum_{i <= M} d(G*_i) >= int_0^{b/2} E_{B-x}[ min(g*_y, M) ] pi(dx) - o(1)`. This proves (b); and
`m*(y) >= sum_{i <= M} d(G*_i)` for every `M`. ∎

**Corollary 59.** (a) *The octave law for counts that are cut off holds exactly when almost
no orbit is unbounded.* The following are equivalent:

  (i)   `d(D) = 0`;
  (ii)  `lim_{M -> infinity} limsup_{y -> infinity} sum_{i <= M} d(G*_i(y)) <= 2/delta`;
  (iii) for every `k_0`, every `r` and every `M`, the lower and the upper limit of
        `sum_{i <= M} d(G_i(y))` as `y -> infinity` lie between `2 rho(r)/delta - eps_1(M)` and
        `2 rho(r)/delta`.

(b) *The conjecture of Pratiher implies that almost no orbit is unbounded.* If
`limsup_{y -> infinity} m*(y) <= 2/delta`, then `d(D) = 0`. Conjecture 7.1 of
arXiv:1608.03600v8 for the modulus 3, added over the classes, says `m*(y) -> 2/delta`.

(c) *Only unbounded orbits come back.* Let `z = y 2^{-sqrt(lambda)/2}`. The set of the odd
`N` whose orbit is bounded and has a point `>= y` after a point below `z` has a natural
density, and this density tends to 0 as `y -> infinity`.

(d) *A bounded orbit does not climb.* The set of the odd `N` whose orbit is bounded and
reaches `N 2^{2 (log2 N)^{1/8} + 1}` has natural density zero. So for almost every odd `N`
the orbit is unbounded or stays below `N^{1 + o(1)}`.

*Proof.* (a) (i) gives (iii) by Theorem 58 (a) and Theorem 54; (iii) for `k_0 = 1`, added
over the classes 1 and 2 (the multiples of 3 on a T-orbit are at its start, and their
mean number in `[y, 2y)` is 0), gives (ii) with `min(g*_y, M) <= min(g_y^(1), M) + min(g_y^(2), M) + 1[N in [y, 2y)]`;
and (ii) gives (i) by Theorem 58 (b). (b) `sum_{i <= M} d(G*_i) <= m*(y)`, and Theorem 58
(b); for the conjecture, Corollary 55 (c). (c) This set is the `A*` of the proof, which
satisfies the hypothesis of Lemma 53. (d) For an integer `h` let `lambda = h + 2 (h-1)^{1/8}`
and `y = 2^lambda`. A member `N` of the set with `2^{h-1} <= N < 2^h` has a bounded orbit
with a point `>= N 2^{2 (log2 N)^{1/8} + 1} >= y`, so it belongs to the set `U*` of the proof
for this `y`. By Lemma 57, as in Step 4 of that proof, for every fixed `B_0 >= L_*(2)` and
all large `h`,

    d_{U*}( [0, 2^h) )  <=  2^{h - L_1}  +  C_0 2^{1 - B_0/2}  +  C'_2 B_0^{-1},        h - L_1  =  -2 (h-1)^{1/8} + lambda^{1/8} + 3,

and `h - L_1 -> -infinity`. The proportion of the set among the odd integers of
`[2^{h-1}, 2^h)` is at most `2 d_{U*}( [0, 2^h) )`, because that block holds half of the odd
integers of `[0, 2^h)`. So it tends to 0 as `h -> infinity`, and the set has density zero. ∎

Remarks.

* *What this says about the open half.* The inequality that Theorem 54 does not prove
  contains the statement that the unbounded orbits have density zero. That is not a
  technical gap. In the other direction, if the unbounded orbits have density zero, then
  the law holds for the counts cut off at any `M`, up to `eps_1(M)`; what would then still be missing for
  the means themselves is a bound for the orbits with many points in one octave, uniformly
  in `y`.
* *Not effective.* Theorem 58 (a) and Corollary 59 (c), (d) hold for `y` above a bound
  `Y(B_0)` with `B_0 >= L_*(2)`, and `L_*` comes from Tao's theorem with constants that are
  not computed. So they give no bound at any given height.
* *If predecessor sets have positive density, density zero means empty.* Suppose that one
  orbit is unbounded, and let `e` be an odd number on it; `e = Syr(N)` for some `N`, so `e`
  is not divisible by 3. Every orbit through `e` is unbounded, so `D` contains `P(e)`, and
  `d(D) >= d(P(e))`. If the positive lower density of
  Mazur's preprint (not refereed; every step checked here and independently reviewed, including its analytic input
  from an earlier paper of his, down to Tao's published Proposition 1.14) holds for every `e` prime to 3, then `d(P(e)) > 0`. So under
  that result `d(D) = 0` holds exactly when no orbit is unbounded; Corollary 59 (a) then
  says that the octave law for cut-off counts is equivalent to the absence of unbounded
  orbits, and (b) that the conjecture of Pratiher implies it. Without that result the
  corollary is about the density of `D` only.
* The bound in (a) of the theorem is not symmetric with (b): the term is `M d(D)` above and
  `d(D)` below. An unbounded orbit crosses the octave at least once more; nothing here
  says how many points it has there when it does.
* The trees of the cycles are treated alike. The theorem distinguishes the unbounded
  orbits from the bounded ones; it does not distinguish the tree of 1 from the tree of
  another cycle.
* (d) of the corollary loses the factor `2^{2 (log2 N)^{1/8}}` to the number of steps of a
  stage. In the model the proportion of the `N` whose orbit reaches `N 2^beta` is of the
  order `2^{-beta}` for every `beta`.
* *Measured* (`src/returns.py`, 200000 random starts for each line). The proportion of the
  starts whose orbit has a point `>= y` after a point below `y 2^{-beta}` is
  `0.61, 0.63, 0.64, 0.66, 0.64, 0.65` times `2^{-beta}` for `beta = 0, 2, 4, 6, 8, 10` at
  `y = 2^30` (starts of 100 binary digits), and `0.61, 0.63, 0.63, 0.65, 0.65, 0.69` at
  `y = 2^45` (starts of 130 binary digits); these are 497 and 510 orbits at `beta = 8`,
  127 and 134 at `beta = 10`. The
  proportion of the odd `N < 2^h` whose orbit reaches `2^{h + beta}` is
  `0.61, 0.62, 0.63, 0.64, 0.58, 0.63` times `2^{-beta}` for the same `beta` at `h = 30`, and
  `0.61, 0.63, 0.62, 0.61, 0.59, 0.57` at `h = 60`. The bound `2^{h - L_1}` of Lemma 57 is the
  bound `2^{-beta}` of the model for such a climb. All these orbits are bounded: they
  return because `beta` is small. The theorem is about `beta = sqrt(log2 y)/2 -> infinity`;
  at `y = 2^45` that is `beta = 3.4`, where the proportion is still 6%. The limit is
  approached slowly.

## The share of an invariant set in an octave

The last two sections count the points of an orbit in an octave `[y, 2y)`. This section
asks how these points are divided between the invariant sets: between the tree of 1 and
the tree of another cycle, if there is one, or between the orbits through 5 and the
others. The answer is: in proportion to the densities, for the counts cut off at a fixed
`M`, in every residue class modulo `3^{k_0}`, and up to the unbounded orbits of the set. So
for a set of bounded orbits the octave law for cut-off counts holds with the factor
`d(G)`, whatever is true of the unbounded orbits elsewhere.

The proof needs one more statement: two starts at a small distance have orbits that meet,
for most starts. It is stated below as (PE). It is proved in `notes/pair-chain.md`
(Corollary 3 there), by the mechanism of a preprint of Petojević and Tamura. Everything
else is proved here from the results above.

**Pairs that meet.** For integers `n >= 0`, `c != 0` (`n + c >= 0`) and `t >= 0` say that `n`
and `n + c` *have met within `t` ticks* if for some `j <= t` the T-orbits have the same
point after `j` steps, `T^j(n) = T^j(n + c)`, and have made the same number of odd steps
up to there. Whether this holds depends only on the residue of `n` modulo `2^t`: the
parities of `n, T(n), ..., T^{t-1}(n)` depend only on that residue, and so do those of the
orbit of `n + c`; and `T^j(n) = (3^p n + q)/2^j`, where `p` is the number of the odd steps
among the first `j` and `q` is determined by the first `j` parities. So with the same
number `p` of odd steps, `T^j(n) = T^j(n + c)` says `q - q' = 3^p c`, which is a condition on
the two sequences of parities. Let `f_t(c)` be the proportion of the residues `n` modulo `2^t` for which `n` and
`n + c` have not met within `t` ticks. If `n` runs through `2^t` consecutive terms of a
progression with an odd difference, it runs through all residues modulo `2^t`, so exactly
`2^t f_t(c)` of these `n` have not met `n + c` within `t` ticks.

    (PE)    For every eps > 0 there are kappa > 0 and t_0 such that
            f_t(c) <= eps    for all t >= t_0 and all c with 0 < |c| <= 2^{kappa t}.

(PE) is true: it is Corollary 3 of `notes/pair-chain.md`, which follows from Theorem 2
there (`f_t(c) <= eps` for `t >= L(eps) log2(2 + |c|) + t_*(eps)`; `kappa = 1/(2 L)`). That proof
is written out in full in the coordinates of that note and follows the mechanism of
Petojević and Tamura (arXiv:2611.39424v1), for whom `f_t(c)` is the quantity `f_n(c)` and
the event is called balanced coalescence; (PE) is also a consequence of their
Proposition 12.1 and of their Theorem 13.19, `f_n(c) <= C sqrt( (1 + log(2 + |c|))/(n + 1) )`.
The proof in `notes/pair-chain.md` has had one independent review, which found no error
(one case missing from an older lemma that it uses, now added). Where this section says
"assume (PE)" the hypothesis is therefore met; it is kept in the statements to show
where it enters.

**Proposition 60 (an invariant set and the first parities; exact form).** Let `N_0 >= 1`
and let `G` be a set of odd positive integers such that every odd `N >= N_0` is in `G`
exactly when `Syr(N)` is (with no condition on `Syr(N)`; this is more than the hypothesis of
Lemma 53, and it is needed). Let `1 <= sigma < beta` be integers, let `X` be an integer with
`X >= 2^beta N_0`, and `B = [X, X + 2^beta)`. Let `psi` be a function on the odd
integers with the period `2^sigma` and with values in `[0, 1]`, and `psi^-` its mean over the
odd residues modulo `2^sigma`. Then

    | sum_{N in B, N odd} 1_G(N) psi(N)  -  psi^- #(G cap B) |  <=  2^{beta-1} Phi  +  2^sigma,        Phi = max_{c even, 0 < c < 2^sigma} f_{beta-1}(3c/2).

For `sigma = 1` the maximum is over the empty set and `Phi = 0`. This does not use (PE).
With (PE) the right side is small against the number `2^{beta-1}`
of the odd integers of `B` as soon as `beta` is large and `sigma/beta` is small: on such a
block, membership in `G` is nearly independent of the first `sigma` parities of the orbit.

*Proof.* Let `N` in `B` be odd and `c` even with `0 < c < 2^sigma`.

*(i) If `N` and `N + c` have met within `beta` ticks, then `1_G(N) = 1_G(N + c)`.* Let
`j <= beta` be a tick at which they have met, and let `e` be the first odd number among
`T^j(N), T^{j+1}(N), ...`. From tick `j` on the two orbits are the same, so `e = Syr^p(N)`
and `e = Syr^{p'}(N + c)`, where `p` and `p'` are the numbers of odd points of the two
orbits before `e`. These odd points are at ticks below `j`. A point of the T-orbit of `N`
at a tick `i <= beta` is at least `2^{-i} N >= 2^{-beta} X >= N_0`, because `T(n) >= n/2`; the
same holds for `N + c`. So the hypothesis applies to each of `N, Syr(N), ..., Syr^{p-1}(N)`,
and `1_G(N) = 1_G(e)`; in the same way `1_G(N + c) = 1_G(e)`.

*(ii) Exactly `2^{beta-1} f_{beta-1}(3c/2)` of the odd `N` in `B` have not met `N + c` within
`beta` ticks.* `N` and `N + c` are odd, so `T(N + c) = T(N) + 3c/2`, both orbits have made
one odd step after the first tick, and their points differ there. So `N` and `N + c` have
met within `beta` ticks exactly when `n = T(N)` and `n + 3c/2` have met within `beta - 1`
ticks. The odd `N` of `B` are `2^{beta-1}` consecutive odd numbers `N_1 + 2 nu`,
`0 <= nu < 2^{beta-1}`, so `n = T(N_1) + 3 nu` runs through `2^{beta-1}` consecutive terms of a
progression with the difference 3.

*(iii)* Put `S_c = sum_{N in B, N odd} 1_G(N + c) psi(N)` for even `c` with `0 <= c < 2^sigma`.
By (i), (ii) and `0 <= psi <= 1`, `|S_c - S_0| <= 2^{beta-1} Phi`. So `S_0` differs from the
mean of the `2^{sigma-1}` numbers `S_c` by at most `2^{beta-1} Phi`. That mean is

    2^{1-sigma} sum_c S_c  =  sum_{N' odd} 1_G(N')  ( 2^{1-sigma} sum_c psi(N' - c) 1[ N' - c in B ] ).

For an odd `N'` in `[X + 2^sigma, X + 2^beta)` all the numbers `N' - c` are in `B`, and they are
a full system of odd residues modulo `2^sigma`, so the inner mean is `psi^-`. For the
`2^{sigma-1}` odd `N'` in `[X, X + 2^sigma)` the inner mean and `psi^-` are both in `[0, 1]`,
and for the `2^{sigma-1}` odd `N'` in `[X + 2^beta, X + 2^beta + 2^sigma)` the inner mean is in
`[0, 1]`. So the mean differs from `psi^- #(G cap B)` by at most `2^sigma`. ∎

**Lemma 61 (the first steps of the orbit and an invariant set).** Assume (PE). Let `G` be
as in Proposition 60. Fix `k_0`, `r` and `M`, and let `lambda`, `b = sqrt(lambda)`,
`n_0 = ceil(6b)`, `H`, `E^H` and the count `c(N)` of the first `n_0` steps be as in the proof
of Theorem 54. Then, as `y -> infinity`,

    sup_{lambda + b/2 <= h <= lambda + b}  | E^H[ 1_G(N) min(c(N), M) ]  -  d(G) E^H[ min(c(N), M) ] |   ->  0.

The same holds for the count `c*(N) = c_1(N) + c_2(N)` of the proof of Theorem 58 (b)
(`k_0 = 1`, the classes 1 and 2 modulo 3 together).

`G` has a natural density `d(G)` by Lemma 53, whose hypothesis is weaker.

*Proof.* *The count as a function of the position.* For a tuple `a` of `n_0` positive
integers let `Pi(a)` be the set of the pairs `(k, m)` with `k_0 <= k <= n_0`,
`0 <= m <= a_k - 1` and `2^m F_{k_0}(a_{k-k_0+1}, ..., a_k) = r mod 3^{k_0}`. For a pair and
real `x >= 0` put

    v_{k,m}(x)  =  2^m 3^k 2^{-s_k} x  +  2^m F_k(a_1, ..., a_k)  =  2^m 3^k 2^{-s_k} ( x + Theta_k ),        Theta_k = sum_{i <= k} 3^{-i} 2^{s_{i-1}},

and let `c(a; x)` be the number of the pairs in `Pi(a)` with `y <= v_{k,m}(x) < 2y`. By the
display in Step 5 of the proof of Theorem 54 and the identity (2),
`c(N) = c(a^(n_0)(N); N)`. Each `v_{k,m}` increases with `x`, so a pair counts exactly for
the `x` in an interval `[xi, xi')`; call `xi` and `xi'` its *jump points*. Between two
positions the count `c(a; .)` changes by at most the number of the jump points between
them. Also `0 < Theta_k <= 2^{s_{k-1}}/2 <= 2^{|a| - 2}`.

*Parameters.* Let `sigma = 4 n_0` and `beta = ceil(h/4)`, and fix an integer `l >= 1`,
`eta = 2^{-l}`. Let `y` be so large that `sigma < beta`, `sigma <= h/2`,
`eta H >= 2^beta N_0` and `eta H >= 2^sigma`. `H` is a multiple of `2^beta` (it is a multiple
of `2^Q`, and `Q = ceil(3h/4) >= beta`). Cut `[0, H)` into the blocks `B_j = [x_j, x_j + 2^beta)`,
`x_j = j 2^beta`; call a block *upper* if `x_j >= eta H`. The other blocks hold at most
`eta H/2 + 2^{beta-1}` odd integers. Write `phi(N) = min(c(N), M)` and, for an odd `N`,

    psi_j(N)  =  min( c(a^(n_0)(N); x_j), M )  if |a^(n_0)(N)| < sigma,        psi_j(N) = 0  otherwise.

The odd `N` with `a^(n_0)(N) = a` are one residue class modulo `2^{|a|+1}` (Step 3 of the
proof of Theorem 54). So `psi_j` has the period `2^sigma`, each tuple `a` with `|a| < sigma`
is taken by `2^{sigma - |a| - 1}` of the `2^{sigma-1}` odd residues, the mean of `psi_j` over
the odd residues is

    Psi_j  =  sum_{|a| < sigma} 2^{-|a|} min( c(a; x_j), M ),

and `sum_{N in B_j, N odd} psi_j(N) = 2^{beta-1} Psi_j`, because `2^sigma` divides `2^beta`.

*(1) Large sums of the valuations.* By (F2) of the proof of Theorem 58, `P^H( |a^(n_0)(N)| >= sigma ) = P( |Geom(2)^{n_0}| >= 4 n_0 )`,
and this is at most `(sqrt 2 - 1)^{-n_0} 2^{-2 n_0} < 0.61^{n_0}` by Markov's inequality for
`2^{|a|/2}`.

*(2) Jump points.* Let `jp(a)` be the number of the jump points in `[eta H, H)` of all the
pairs `(k, m)` with `1 <= k <= n_0`, `0 <= m <= a_k - 1`. Claim:

    sum_{|a| < sigma} 2^{-|a|} jp(a)  <=  C_eta  :=  4 (l + 3)/p_1,

with the `p_1` of Step 6 of the proof of Theorem 54. Let `x` in `[eta H, H)` be a jump
point of a pair, so that `v_{k,m}(x)` is `y` or `2y`. Since
`Theta_k <= 2^{|a|-2} < 2^sigma <= eta H <= x`,

    2^m 3^k 2^{-s_k} x  <=  v_{k,m}(x)  <=  2 * 2^m 3^k 2^{-s_k} x,        so        y/2  <=  2^m 3^k 2^{-s_k} x  <=  2y,

and with `eta H <= x < H`: `eta y/2 <= 2^m 3^k 2^{-s_k} eta H <= 2y`. In the notation of that
Step 6, with `zeta = l`, this says that the value `W = m + k theta - s_k + h' - l` of the walk
at this pair lies in `[lambda - l - 1, lambda + 1]`. This interval is covered by the `l + 3`
intervals `[lambda + i, lambda + i + 1)`, `-l - 1 <= i <= 1`. By the argument of Step 6, which
uses nothing about the start of the walk, the walk visits each of them at most
`sum_{i >= 0} (1 - p_1/2)^i = 2/p_1` times in the mean. Each pair has two jump points.

*(3) Freezing the position inside a block.* Let `B_j` be an upper block, `N` in `B_j` odd
with `a = a^(n_0)(N)`, `|a| < sigma`. Then `|phi(N) - psi_j(N)| <= |c(a; N) - c(a; x_j)|` is at
most the number of the jump points of the pairs of `Pi(a)` in `(x_j, N]`, hence in `B_j`.
`B_j` holds `2^{beta - |a| - 1}` odd `N` with this `a`. Summed over the upper blocks, which lie
in `[eta H, H)`, and with (2),

    sum_{j upper} sum_{N in B_j odd, |a(N)| < sigma} | phi(N) - psi_j(N) |  <=  sum_{|a| < sigma} 2^{beta - |a| - 1} jp(a)  <=  2^{beta-1} C_eta.

*(4) Inside a block.* Proposition 60 with `psi = psi_j/M` and `X = x_j >= eta H >= 2^beta N_0`
gives, for every upper block, with `g_j = #(G cap B_j)`,

    | sum_{N in B_j odd} 1_G(N) psi_j(N)  -  Psi_j g_j |  <=  M ( 2^{beta-1} Phi + 2^sigma ),        Phi = max_{c even, 0 < c < 2^sigma} f_{beta-1}(3c/2).

Here `3c/2 < 2^{sigma+1}`, and `(sigma + 1)/(beta - 1)` tends to 0 as `y -> infinity`, because
`sigma <= 24 sqrt(lambda) + 4` and `beta >= lambda/4`. So by (PE), `Phi` tends to 0,
uniformly in `h`.

*(5) The density of `G`.* Let `S(x) = #(G cap [0, x)) - d(G) x/2` and
`eps_G(X) = sup_{x >= X} |S(x)|/x`, which tends to 0 as `X -> infinity`. Since
`g_j - d(G) 2^{beta-1} = S(x_{j+1}) - S(x_j)`, summation by parts over the upper blocks
`j_0 <= j <= j_1` gives

    | sum_j Psi_j ( g_j - d(G) 2^{beta-1} ) |  <=  ( Psi_{j_0} + Psi_{j_1} + sum_{j > j_0} |Psi_j - Psi_{j-1}| ) max_{j_0 <= j <= j_1 + 1} |S(x_j)|  <=  ( 2M + C_eta ) H eps_G(eta H)

(with `x_{j_1 + 1} = H`): `|Psi_j - Psi_{j-1}|` is at most `sum_{|a| < sigma} 2^{-|a|}` times the
number of the jump points in `(x_{j-1}, x_j]`, and these intervals lie in `[eta H, H)`, so (2)
applies.

*Together.* Write `Sigma'` for the sum over the odd `N` of the upper blocks. By (1) and
(3), `Sigma' |phi - psi_j| <= M (H/2) 0.61^{n_0} + 2^{beta-1} C_eta =: e_1`. So

    Sigma' 1_G phi  =  sum_j Psi_j g_j  +  O_1,        d(G) Sigma' phi  =  d(G) sum_j Psi_j 2^{beta-1}  +  O_2,

with `|O_1| <= e_1 + H 2^{-beta} M ( 2^{beta-1} Phi + 2^sigma )` by (4) and `|O_2| <= e_1`, and the
two sums over `j` differ by at most `(2M + C_eta) H eps_G(eta H)` by (5). The odd `N` outside
the upper blocks contribute at most `M (eta H/2 + 2^{beta-1})` to either side. Divided by
the number `H/2` of the odd integers of `[0, H)`:

    | E^H[ 1_G phi ] - d(G) E^H[ phi ] |  <=  M ( eta + 2^beta/H )  +  2 M 0.61^{n_0}  +  2^{beta+1} C_eta / H  +  M ( Phi + 2^{sigma+1-beta} )  +  2 (2M + C_eta) eps_G(eta H).

As `y -> infinity` with `eta` fixed, every term but `M eta` tends to 0, uniformly in `h`
(`H >= 2^{h-1}`, `beta <= h/4 + 1`). Then let `eta -> 0`.

For `c*` the proof is the same with `Pi(a)` the set of all pairs with `k >= 1`. ∎

**Theorem 62 (the octave law on an invariant set, up to its unbounded orbits).** Assume
(PE). Let `N_0 >= 1` and let `G` be a set of odd positive integers such that every odd
`N >= N_0` is in `G` exactly when `Syr(N)` is. Then for all `k_0`, `r` and `i` the set
`G cap G_i(y)` has a natural density, `sum_{i <= M} d(G cap G_i(y))` is the mean of
`1_G(N) min(g_y(N), M)` over the odd integers, and for every integer `M >= 1`, as
`y -> infinity`,

    (a)    liminf sum_{i <= M} d( G cap G_i(y) )   >=  d(G) ( 2 rho(r)/delta - eps_1(M) );

    (b)    limsup sum_{i <= M} d( G cap G_i(y) )   <=  d(G) 2 rho(r)/delta  +  M d(G cap D);

    (c)    liminf sum_{i <= M} d( G cap G*_i(y) )  >=  d(G) ( 2/delta - eps_3(M) )  +  d(G cap D),

with the `eps_1`, `eps_3` of Theorems 54 and 58, and with `D` the set of the unbounded
orbits. (b) holds for `G*_i` with `2/delta` in the place of `2 rho(r)/delta`.

Moreover, let `m_M(y) = sum_{i <= M} d(G_i(y))`, the mean of `min(g_y, M)` over all odd
integers, and `m~_M(y) = int_0^{b/2} E^{H(B-x)}[ min(c, M) ] pi(dx)`, the mean of the true count of the
first `n_0` steps under the uniform law on `[0, H)`, averaged against `pi` (by (F2), (F3) it
is the model value `int E[ min(c~, M) ] pi(dx)` up to `o(1)`). Neither
depends on `G`. Then, as `y -> infinity`,

    (d)    -M d(G) d(D) - o(1)  <=  sum_{i <= M} d( G cap G_i(y) )  -  d(G) m_M(y)   <=  M d(G cap D) + o(1),

    (e)              -o(1)  <=  sum_{i <= M} d( G cap G_i(y) )  -  d(G) m~_M(y)  <=  M d(G cap D) + o(1).

So for a set with `d(G cap D) = 0` the mean count is `d(G)` times a number that does not
depend on `G`, up to an error that tends to 0 for every fixed `M` (not only up to
`eps_1(M)`); by (e) this does not need `d(D) = 0`, by (d) it is `d(G)` times the mean over
all starts if also `d(D) = 0`. (For `G*_i` I have not written the corresponding statement:
there the upper and the lower bound of the proof of Theorem 58 use different counts.)

*Proof.* `G cap D` is invariant above `N_0`, so it has a natural density. For an odd `N`
with `N >= 2y >= N_0` and `Syr(N) >= 2y`, `N` is in `G` exactly when `Syr(N)` is, and
`g_y(N) = g_y(Syr(N))`, `g*_y(N) = g*_y(Syr(N))` (Step 1 of the proof of Theorem 54). So for
`y >= N_0/2` the sets `G cap G_i` and `G cap G*_i` satisfy the hypothesis of Lemma 53 with
the threshold `2y`. They have natural densities, and Lemma 53 with `A = 2`, summed over
`i <= M`, gives as in Step 2 of the proof of Theorem 54 and Step 1 of the proof of
Theorem 58

    | sum_{i <= M} d(G cap G_i)  -  int_0^{b/2} E_{B-x}[ 1_G min(g_y, M) ] pi(dx) |  <=  M pi( (b/2, infinity) )  +  M ( C_2 B^{-1} + 2 C 2^{3 (B+1)^{1/8} - b} ),

and the right side tends to 0. So it is enough to bound `E_h[ 1_G min(g_y, M) ]` for `h` in
`[lambda + b/2, lambda + b]`, uniformly. "o(1)" stands for a quantity that tends to 0 as
`y -> infinity`, uniformly in these `h`.

(a) By Step 3 of the proof of Theorem 54, `min(g_y, M) >= min(c, M) - M 1[R]` and
`E_h f >= (1 - 2^{2-h/4}) E^H f` for `f >= 0`; by its Step 4 with (F1), `P_h(R)` tends to 0.
With Lemma 61 and Steps 5 to 7 of that proof,

    E_h[ 1_G min(g_y, M) ]  >=  E^H[ 1_G min(c, M) ] - o(1)  =  d(G) E^H[ min(c, M) ] - o(1)  >=  d(G) ( 2 rho(r)/delta - eps_1(M) ) - o(1).

(b) By Step 2 of the proof of Theorem 58, `1_G min(g_y, M) <= 1_G min(c, M) + M early + M 1_G late`,
`P_h(early = 1)` tends to 0, and by its Step 4

    1_G late  <=  1[ Syr^{n_0}(N) >= z ]  +  1[ N in G cap D ]  +  1[ N in A(z, y) \ D ],

where the first and the third term have probabilities that tend to 0. `P_h(G cap D)`
tends to `d(G cap D)`. By (F1), Lemma 61, (F2), (F3) and Step 3 of that proof,

    E_h[ 1_G min(c, M) ]  <=  E^H[ 1_G min(c, M) ] + M 2^{2-h/4}  =  d(G) E^H[ min(c, M) ] + o(1)  <=  d(G) E c~ + o(1),        limsup E c~ <= 2 rho(r)/delta.

(c) Multiply the inequality of the proof of Theorem 58 (b) by `1_G`:

    1_G min(g*_y, M)  >=  1_G min(c_1, M_2) + 1_G min(c_2, M_2)  +  1[ N in G cap D, Syr^{n_0}(N) < y ]  -  1_G 1[ c* >= M ]  -  M 1[R].

The first two terms are treated as in (a). `Syr^{n_0}(N) >= y` has a probability that tends
to 0. `1[c* >= M] = min(c*, M) - min(c*, M - 1)`, so by (F1) and Lemma 61 for `c*`,
`E_h[ 1_G 1[c* >= M] ] = d(G) P^H( c* >= M ) + o(1)`, and `P^H(c* >= M) <= (1 - p_1/2)^{M-1} + o(1)` by
(F2), (F3) and Step 6, as in the proof of Theorem 58 (b). (For `M = 1`, where `M_2 = 0`, see
the proof of Theorem 58 (b).)

(d), (e) The first steps of (a) and of (b), before Lemma 61 is used, give

    E^H[ 1_G min(c, M) ] - o(1)  <=  E_h[ 1_G min(g_y, M) ]  <=  E^H[ 1_G min(c, M) ] + M P_h(G cap D) + o(1),

and the same for the set of all odd integers in the place of `G`, with `P_h(D)`. By Lemma 61,
`E^H[ 1_G min(c, M) ] = d(G) E^H[ min(c, M) ] + o(1)`. This gives (e) after integration against
`pi` as above; for (d) subtract `d(G)` times the inequalities for all odd integers. In both,
`P_h(G cap D)` and `P_h(D)` tend to `d(G cap D)` and `d(D)`, uniformly in `h`. ∎

**Corollary 63.** Assume (PE).

(a) *A set of bounded orbits has its share of every octave.* Let `G` be as in Theorem 62
and suppose that no member of `G` has an unbounded orbit (or only that `d(G cap D) = 0`).
Then for every `k_0`, `r` and `M` the lower and the upper limit of
`sum_{i <= M} d(G cap G_i(y))` as `y -> infinity` lie between `d(G) (2 rho(r)/delta - eps_1(M))`
and `d(G) 2 rho(r)/delta`. This applies to the set of the `N` whose orbit ends in a given
cycle, to the set of the `N` whose orbit passes through a given odd number `a` with a
bounded orbit (with `N_0 = a + 1`), and to the set of all `N` with a bounded orbit, for
which `d(G) = 1 - d(D)`.

(b) *The same per member.* If moreover `d(G) > 0`, the mean of `min(g_y(N), M)` over the
members `N` of `G` is, in the limit, between `2 rho(r)/delta - eps_1(M)` and
`2 rho(r)/delta`. These bounds do not depend on `G`. More precisely, by Theorem 62 (e),
it is `m~_M(y) + o(1)` for every fixed `M`, where `m~_M(y)` does not depend on `G`.

(c) *The roots of `G` in an octave.* Let `G` be invariant (`N_0 = 1`). Then the mean of
`1_G g_y^odd` over the odd integers is the sum of `d(P(e))` over the odd `e` in `E(y) cap G`, and

    liminf_{y -> infinity}  sum_{e in E(y) cap G, e odd} d(P(e))  >=  d(G) rho(r)/delta.

(d) *Which sets carry the excess.* For `G` as in Theorem 62, the upper limit of
`sum_{i <= M} d(G cap G*_i(y))` is at most `d(G) 2/delta` for every `M` if and only if
`d(G cap D) = 0`.

*Proof.* (a) Theorem 62 (a) and (b). The three sets satisfy the hypothesis of
Theorem 62 (every odd `N >= N_0` is in the set exactly when `Syr(N)` is, with `N_0 = 1`,
`a + 1` and 1), and all three are disjoint from `D`: the first and the third because an
orbit is bounded exactly when it ends in a cycle, the second because its members reach
`a`, whose orbit is bounded. (b) Divide by `d(G)`: the mean over the members of `G` below `x` is the mean
of `1_G min(g_y, M)` over the odd integers below `x`, divided by the proportion of `G`.
(c) For an invariant `G` and an odd `e`, `1_G(N) 1[e on the orbit of N] = 1_G(e) 1[N in P(e)]`.
The inequality is Theorem 62 (a) for the odd points: in the proofs of Theorem 54 and of
Lemma 61 read every sum over `m` as the term `m = 0` only, and let `M -> infinity` at the
end as in Theorem 54. (d) Theorem 62 (b) for `G*_i`, and Theorem 62 (c) with
`M -> infinity`. ∎

Remarks.

* *What it says about two trees.* If there were a second cycle, the set `G_1` of the
  starts that reach 1 and the set `G_2` of the starts that end in the other cycle would
  both be covered by (a) and (b), and if both had positive density, then by (b) and by
  Theorem 62 (e) the mean count per member, cut off at `M` and in a residue class modulo
  `3^{k_0}`, would be `m~_M(y) + o(1)` for both: the same number. The same holds for the
  orbits through 5, which exist, if their density is positive (which is not proved), and,
  up to the unbounded orbits, for the orbits not through 5. So these counts do not
  distinguish one tree from another, and they cannot show that a tree is small or that
  it is large. In the language of Corollary 55 (a): the trees whose roots are
  the odd members of the tree of 1 in `[y, 2y)` have densities that add up, in the lower
  limit, to at least `d_1/delta = 2.409 d_1`, by (c). In the other direction (a) bounds only
  the counts that are cut off at `M`.
* *What it adds to Corollary 59.* There the octave law for cut-off counts was equivalent
  to `d(D) = 0`. By (a) and (d) the excess is carried by the unbounded orbits alone, set
  by set: on the bounded orbits the law holds, up to `eps_1(M)`, with the factor
  `1 - d(D)`.
* *Relation to the literature.* The idea of the proof of Proposition 60, to compare `N`
  with `N + c` and to average over the shift `c`, is that of Lemma 12.39 of Petojević and
  Tamura (arXiv:2611.39424v1), who use it to show that a `T`-invariant set has equal
  shares in the residue classes modulo an odd `d` on `[1, x]`, and from there for all
  moduli up to a power of `x` (their Theorem 12.40). Proposition 60 is the same argument
  for functions of the first `sigma` parities on a block. What is added here is its use:
  the statement jointly with the count of the first steps (Lemma 61), and through it the
  division of the octave law between invariant sets (Theorem 62, Corollary 63), which I
  did not find in that preprint or in Pratiher's. I have not searched beyond the papers
  listed in `notes/literature-2026.md`.
* *What (PE) is used for.* Only for step (4) of Lemma 61. It is proved in
  `notes/pair-chain.md` (Corollary 3), with no rate; Theorem 3 there adds the rate
  `f_t(c) <= C_3 sqrt( (1 + log2(2 + |c|))/t )` with `C_3` not computed. For a fixed `sigma`,
  Corollary 39 already says that an invariant set has the density `d(G)` in every residue
  class modulo `2^sigma`. But the error term behind it (Theorem 38) is small only for
  moduli `3^k` with `k` of the order `log log x`, and Lemma 61 needs `sigma` of the order
  `sqrt(log x)`, because the first `6 sqrt(lambda)` steps of the orbit are those that bring
  it down to the octave.
* *Not effective.* Lemma 61 needs `sigma = 4 n_0 < beta = ceil(h/4)`, which fails for every
  `h` of the range when `lambda < 9041` (and holds for every `h` from about `lambda = 9137`),
  and it needs `f_{beta-1}(c)` small for `c < 2^{sigma+1}`, while already `f_t(1) sqrt(t)` is
  about 11 for `t` between 4096 and 65536 (`notes/pair-chain.md`). With the rate of
  Theorem 3 there and a constant of that size, the bound for `Phi` is about
  `90 lambda^{-1/4}` (a reviewer's estimate), below 1 only for `lambda` above about
  `6 * 10^7`. So at every height that can be reached by computation the proof says
  nothing. The measurement below is at such heights.
* *Measured* (`src/octave_share.py`, `10^6` random starts of 130 binary digits, `y = 2^45`,
  the count of all points). For the orbits through 5, 7, 17 and 85, which are a
  proportion `0.9376`, `0.1912`, `0.4607` and `0.0237` of the starts, the mean of
  `1_G min(g, M)` against the proportion times the mean of `min(g, M)`:

  | root | `M = 2` | `M = 8` | no cut-off |
  |---|---|---|---|
  | 5 | 1.6909 / 1.6910 | 3.8295 / 3.8306 | 4.5110 / 4.5132 |
  | 7 | 0.3450 / 0.3448 | 0.7814 / 0.7810 | 0.9209 / 0.9202 |
  | 17 | 0.8310 / 0.8309 | 1.8830 / 1.8822 | 2.2182 / 2.2176 |
  | 85 | 0.0428 / 0.0428 | 0.0972 / 0.0969 | 0.1150 / 0.1142 |

  Over the four roots, the cut-offs `M = 1, 2, 4, 8` and none, the two octaves `2^30` and
  `2^45` and the counts of all points and of the odd points (72 comparisons, not
  independent; for the count of all points cut off at 1 the two sides are equal, because
  every one of these orbits has a point in the octave), the largest difference is 2.1
  standard errors. So no dependence between the tree and the count is visible at these
  heights, at a resolution of about `0.001`. This is what Theorem 62 (d) predicts if
  `d(D) = 0`; the bounds (a), (b) alone, with the slack `eps_1(M)`, which is above
  `2/delta` for every `M <= 24`, would not predict it at these cut-offs.

## Upper bounds for the density of a tree: the least ancestor

Corollary 52 bounds `d(P(a))` from below. From above, Theorem 58 (a) with `M = 1` bounds it
asymptotically: for `a` in a class `r` modulo `3^k`, `P(a)` is inside the set of the starts
whose orbit meets that class in the octave of `a`, so, with the largest atom
`max_r rho(r) <= (2/3)^k` of Tao's random variable (proof of Theorem 64 below),
`limsup_{a -> infinity} d(P(a)) <= 2 (2/3)^k/delta + d(D)` for every `k`, that is,

    limsup_{a -> infinity}  d(P(a))  <=  d(D),

where `D` is the set of the starts with an unbounded orbit. This says nothing for a single
`a`, and nothing at all if `d(D) > 0`. This section gives a bound for every single `a` that
does not involve `D`. It is in terms of the *least ancestor* of `a`,

    m(a)  =  min P(a),        the least odd number whose Syracuse orbit contains a  (so m(a) <= a).

For real `z >= 2` and odd `N`, `Pass_z(N)` is the first member of `N, Syr(N), ...` below `z`
(if there is one), and for a set `S` of odd numbers below `z`

    G_z(S)  =  { N odd :  N >= z,  Pass_z(N) in S },        G_z(p) = G_z({p}).

**Theorem 64 (the first passage below a level does not concentrate).** For every `A >= 1`
there is `C_A`, and there is an absolute `C`, such that for every real `z >= 2` and every
set `S` of odd numbers below `z` the set `G_z(S)` has a natural density among the odd
integers, and

    d(G_z(S))  <=  C_A (log z)^{-A}  +  C |S| 2^{10 (log2 z)^{1/2}} / z.

In particular `d(G_z(p)) <= C_A (log z)^{-A}` for every odd `p < z`, and the same bound holds
for every set `S` of at most `z 2^{-11 (log2 z)^{1/2}}` targets.

*Proof.* Put `lambda = log2 z`, `b = lambda^{1/2}`, `B = lambda + b`, `n_0 = ceil(10 b)`. It is
enough to take `lambda` larger than a constant depending on `A`. Let `G = G_z(S) ∪ S`. Let
`N >= z` be odd. If `Syr(N) >= z`, then `Pass_z(N) = Pass_z(Syr(N))` and neither `N` nor
`Syr(N)` is in `S`; if `Syr(N) < z`, then `Pass_z(N) = Syr(N)`. In both cases `N` is in `G`
exactly when `Syr(N)` is, so Lemma 53 applies with `N_0 = z`. So `d(G) = d(G_z(S))` exists
and, with `f(h) = d_G([0, 2^h))`,

    d(G)  <=  int_0^infinity f(B - x) pi(dx)  +  C_A B^{1-A}  +  C 2^{3 (B+1)^{1/8} - b}.

*The smoothing law.* `pi` has the density `P(H > x)/E H` (Theorem 32). At the ladder epoch
`tau` the walk crosses 0 from `u = U_{tau-1} <= 0` with `a_tau > log2 3 - u`, and
`H = u + a_tau - log2 3`; since `P(a > s + x | a > s) <= 2^{-floor(x)}` for the geometric law,
`P(H > x) <= 2^{1-x}`. So `pi((b/2, infinity)) <= C 2^{-b/2}`, and as `f <= 1` the part
`x > b/2` of the integral is at most that.

*The count below `2^h`.* Let `0 <= x <= b/2` and `h = B - x`, so `lambda + b/2 <= h <= lambda + b`.
`h` is real; the odd integers below `2^h` number `2^{h-1}(1 + o(1))`, and a residue class
modulo `2^{t+1}` has at most `2^{h-1-t} + 1` members below `2^h`. Let `N` be an odd member of
`G` below `2^h` that is not in `S`, `p = Pass_z(N)`, and `n >= 1` the step with
`Syr^n(N) = p`; then `Syr^k(N) >= z` for `k < n`. Below, `lambda` is so large that
`(3/2)^{n_0} <= z/2` and `1.685 n_0 + 1 <= h - 1`.

(i) `n > n_0`. Then `Syr^{n_0}(N) >= z`. With `a = a^(n_0)(N)` and `t = |a|`,
`Syr^{n_0}(N) = (3^{n_0} N + c)/2^t` with `0 <= c < 2^t (3/2)^{n_0}` (the offset is
`sum_j 3^{n_0 - j} 2^{a_1 + ... + a_{j-1}}` and `a_1 + ... + a_{j-1} <= t - (n_0 - j + 1)`). So
`z <= 3^{n_0} 2^{h-t} + z/2`, that is `t < h - lambda + n_0 log2 3 + 1 <= 1.685 n_0 + 1`
(as `h - lambda <= b <= n_0/10`). By T1 the odd integers below `2^h` with a given tuple `a` of
sum `t <= h - 1` are one class modulo `2^{t+1}`, at most `2^{h-1-t}(1 + 2^{t+1-h})` of them, and
`t + 1 - h <= 1.685 n_0 + 2 - lambda - b/2` tends to `-infinity`. So the proportion of the odd
integers below `2^h` in case (i), whatever `S` is, is at most `(1 + o(1)) P(S_{n_0} <= 1.685 n_0 + 1)`,
with `S_n` a sum of `n` independent `Geom(2)` variables, and by Chernoff's bound
(`e^{-0.207 a}`) this is at most `1.3 * 0.9709^{n_0} <= 1.3 e^{-0.29 b}`.

(ii) `n <= n_0`. Let `q = Syr^{n-1}(N)`. Then `q >= z` and `Syr(q) = p`, so
`q = q_e = (2^e p - 1)/3` for some `e` with `2^e p > 3z`. If `n = 1`, `N = q_e < 2^h`, which
leaves at most `h + 2` values for each `p`. If `n = k + 1 >= 2`, then `Syr^k(N) = q_e`, and the
following count applies.

*Claim.* For odd `q >= z` and `1 <= k <= n_0`, at most `4 * 2^k 2^h/q` odd `N < 2^h` have
`Syr^k(N) = q`. Indeed, the tuple `w` of the first `k` valuations, of sum `s`, determines
`N = (2^s q - c_w)/3^k`, so it suffices to count the tuples. From `2^s q = 3^k N + c_w` and
`c_w < 2^s (3/2)^k <= 2^s q/2` we get `2^s < 2 * 3^k 2^h/q`; and modulo `3^k`,
`q = c_w 2^{-s} = Z_k(w)`, where `Z_k = 2^{-a_k}(3 Z_{k-1} + 1)` is the Syracuse offset of the
letters `a_1, ..., a_k`. For independent `Geom(2)` letters the largest point mass of `Z_k`
modulo `3^k` is at most `(2/3)^k`: given the residue of `Z_k`, its residue modulo 3 fixes the
parity of `a_k`, each `a_k` of that parity fixes the residue of `Z_{k-1}` modulo `3^{k-1}`, and
one parity has probability at most `2/3` (this is (8.9) of Mazur's log-time paper). A tuple of
sum `s` has probability `2^{-s}`, so at most `2^s (2/3)^k` tuples of sum `s` have `Z_k = q`, and
the sum over `s < log2(2 * 3^k 2^h/q)` is at most `4 * 2^k 2^h/q`.

Since `q_e >= 2^e p/6` and the least admissible `e` has `2^e p > 3z`,
`sum_e 1/q_e <= 12/(3z) = 4/z`. So case (ii) contains at most
`h + 2 + sum_{k=1}^{n_0 - 1} 16 * 2^k 2^h/z <= h + 2 + 32 * 2^{n_0} 2^h/z` integers for each `p`
in `S` (16 would do in place of 32).

Hence, with the members of `S`,

    f(h)  <=  1.3 e^{-0.29 b}  +  |S| (65 * 2^{n_0}/z + (h + 4) 2^{1-h}),

and, as `2^{n_0} <= 2^{10 b + 1}` and `2^{-h} <= 1/z`,

    d(G_z(S))  <=  C_A B^{1-A} + C 2^{3 (B+1)^{1/8} - b} + C 2^{-b/2} + 1.3 e^{-0.29 b} + C |S| 2^{10 b}/z.

With `b = lambda^{1/2}` the second, third and fourth terms are at most `C e^{-c sqrt(log z)}`,
below any power of `log z`; the first is at most `C_A lambda^{1-A}`. Replace `A` by `A + 1`. ∎

The constants `C_A` come from Theorem 32 and are not computed. What the proof uses is that
the members of `G_z(S)` stay at least `z` until they reach `S`. A tree `P(a)` has no such
property in general: orbits can fall below `a` and climb back to it, and then `d(P(a))` can
be large (the hubs measured below). The bound is far from what is measured: sampled with
`2 * 10^7` starts for each `z`, the largest atom `z d(G_z(p))` is about 21, 26, 42 and 52 at
`z = 2^10, 2^14, 2^18, 2^22` (the last inflated by the counting noise, with about 250 hits
per atom), so the atoms are close to `1/z`, as the renewal picture predicts.

**Corollary 65 (an upper bound for the density of a tree).** For every `A >= 1` there is
`C_A` such that for every odd `a`

    d(P(a))  <=  C_A (log (m(a) + 1))^{-A}.

*Proof.* We may assume `z = m(a) >= 2`. Every member of `P(a)` is at least `z`, and so is
every point of its orbit up to its first visit to `a`, since such points are members of
`P(a)`. If the orbit of `a` has a point below `z`, let `p' = Pass_z(a)`: the orbit of a member
`N` of `P(a)` stays at least `z` up to `a` and then follows the orbit of `a`, so
`Pass_z(N) = p'`, and `P(a)` is contained in `G_z(p')`; apply Theorem 64. Otherwise the
orbit of every member of `P(a)` stays at least `z` for ever (also its T-orbit, whose points
between two odd points are at least the later one), and Corollary 24 gives the bound. ∎

**Corollary 66 (trees, least ancestors and unbounded orbits).** For `y >= 1` let `b*(y)` be
the least odd number whose orbit has a point at least `y`; `b*(y) -> infinity` exactly when
every orbit is bounded.

(a) For every `A`, `sup_{a odd, a >= y} d(P(a)) <= C_A (log (b*(y) + 1))^{-A}`.

(b) *Heavy points lie on finitely many orbits.* For every `c > 0` the odd `a` with
`d(P(a)) >= c` lie on the orbits of the odd `b <= K_c`, with `K_c = exp((C_A/c)^{1/A})` for any
`A`. All but finitely many of them lie on unbounded orbits, and for those `P(a)` is inside
`D`. So if there are infinitely many, then `d(D) >= c`; and a *trunk*, a sequence of distinct
`a_i`, each on the orbit of the next, with `d(P(a_i)) >= c`, is from some `i` on a part of
one unbounded orbit.

(c) *Two-sided, given Mazur's theorem.* For odd `a` prime to 3 let `m'(a) = m(a)` if
`3 ∤ m(a)` and `m'(a) = Syr(m(a))` otherwise. Then `m'(a)` is in `P(a)`, is prime to 3 and is
at most `(3 m(a) + 1)/2`, and

    d(P(m'(a)))  <=  d(P(a))  <=  C_A (log (m(a) + 1))^{-A},

where the left side is positive by Mazur's theorem and depends only on `m(a)`. So for every
sequence `a_i` of odd numbers prime to 3, `d(P(a_i)) -> 0` exactly when `m(a_i) -> infinity`.

(d) Given Mazur's theorem, the following are equivalent: (i) every orbit is bounded;
(ii) `d(P(a)) -> 0` as `a -> infinity`; (iii) `m(a) -> infinity` as `a -> infinity`;
(iv) `d(D) = 0`.

*Proof.* (a) For `a >= y`, `m(a)` is an odd number whose orbit contains `a`, so
`m(a) >= b*(y)`; apply Corollary 65. `b*` does not decrease. If an orbit, of `b_0`, is
unbounded, `b*(y) <= b_0` for all `y`. If every orbit is bounded, the finitely many odd
`b <= K` have a common bound `W_K` for their orbits, and `b*(y) > K` for `y > W_K`.
(b) By Corollary 65, `d(P(a)) >= c` gives `m(a) <= K_c`, and `a` is on the orbit of `m(a)`.
The bounded orbits among those of the odd `b <= K_c` contain finitely many points; a member
of `P(a)` with `a` on an unbounded orbit has an unbounded orbit. For a trunk, `P(a_{i+1})`
is inside `P(a_i)`, so `m(a_i)` does not decrease; it is at most `K_c`, so it is eventually a
constant `m*`, whose orbit contains all `a_i` from some `i` on; it is unbounded, as the `a_i`
are distinct.
(c) If `3 | m(a)`, then `m(a) != a`, so `Syr(m(a))` is on the way from `m(a)` to `a`; Syracuse
values are prime to 3, and `Syr(m) <= (3m + 1)/2`. `P(m'(a))` is inside `P(a)`; its density
exists (Theorem 54, Step 1) and is positive by Mazur's theorem. If `m(a_i) <= K` along a
subsequence, `m'(a_i)` takes finitely many values there, so `d(P(a_i))` stays above their
least density. (d) (i) gives (iv), as `D` is then empty. (iv) gives (ii) by (b) (or by
Theorem 58, as above). (ii) gives (i): an unbounded orbit `o_0, o_1, ...` may be taken to
start with `o_0` prime to 3 (a Syracuse value is never divisible by 3); then `P(o_0)` is
contained in every `P(o_j)`, its density is positive by Mazur's theorem, and the `o_j` are
not bounded. (i) gives (iii): if `m(a) <= K` for infinitely many `a`, one odd `b <= K` has
infinitely many of them on its orbit. (iii) gives (ii) by Corollary 65. ∎

The lower half of the octave law also says that the trees are far from flat at the scale of
single points. With `<f>_k` the mean over `Z/3^k` and `rho_k = (2/3) 3^k mu_k` as in
`notes/predecessor-constant.md`:

**Corollary 67 (the trees are not flat at the scale of a point).** For every `k`,

    liminf_{y -> infinity}  y sum_{a odd, y <= a < 2y} d(P(a))^2  >=  (9/(2 delta^2)) <rho_k^2>_k,
    liminf_{y -> infinity}  y max_{a odd, y <= a < 2y} d(P(a))  >=  (2/delta) (3/2)^k.

The right sides tend to infinity with `k` (the first at least linearly, by Proposition D
there). So `y sum d(P(a))^2 -> infinity`: for every constant `C` and all large `y`, two
independent random starts have, in the mean, more than `C/y` common odd points in `[y, 2y)`
(trees of equal density on the odd numbers prime to 3 would give `3/(delta^2 y)`, about
`17.4/y`); and `y max d(P(a)) -> infinity`. The second statement needs only Theorem 54 and the
class of `-1`; the non-square-integrability is used for the first.

*Proof.* For a class `r` modulo `3^k` let `E_r(y)` be the odd `a` of `[y, 2y)` with
`a = r mod 3^k`; it has at most `y/(2 * 3^k) + 1` members, and by Theorem 54 the sum of
`d(P(a))` over it is at least `P_k(r)/delta - o(1)`, where
`P_k(r) = P(Syrac(Z/3^k Z) = r) = (3/(2 * 3^k)) rho_k(r)` is the probability written `rho(r)` in
Theorem 54 (with `k_0 = k`); `rho_k` here is the density of `predecessor-constant.md`. By Cauchy and Schwarz the sum of
`d(P(a))^2` over `E_r(y)` is at least the square of that sum divided by the number of
members, so in the limit `y sum d(P(a))^2 >= 2 * 3^k delta^{-2} sum_r P_k(r)^2
= (9/(2 delta^2)) <rho_k^2>_k`. The largest `d(P(a))` on `E_r(y)` is at least the mean, so
`y max d(P(a)) >= 2 * 3^k P_k(r)/delta - o(1)`; for `r = -1`, the fixed point of
`z -> (3z + 1)/2`, `P_k(-1) >= 2^{-k}` (all valuations equal to 1). ∎

Measured, `y sum d(P(a))^2` is 148, 176 and 243 at `y = 2^20, 2^24, 2^28` (the largest 100
trees carry 46%, 32% and 32% of it; an independent review regenerated all three). The
corollary is a statement for fixed `k` as `y -> infinity`. It gives no bound at a given `y`
for the `k` with `3^k` about `y`: at `k = 13`, `y = 2^20` most classes modulo `3^13` contain no
odd point of the octave. For comparison only, the right side is 84, 95 and 106 at
`k = 13, 15, 17` (`<rho_k^2>_k = 3.23, 3.65, 4.07`), and 63 at `k = 9`, where each unit class has
about 27 members at `2^20`. The measured values are larger by the factors 1.8, 1.9 and 2.3, and
they grow faster. The next section measures the same sum pair by pair, up to `2^24`, and says
where the growth comes from.

Remarks.

* *What is new here.* The qualitative statements "if `d(D) = 0` then `d(P(a)) -> 0`" and
  "infinitely many `a` with `d(P(a)) >= c` force `d(D) >= c`" already follow from Theorem 58,
  without Mazur's theorem, as at the start of this section. New are Theorem 64, the bound of
  Corollary 65 for every single `a` (valid also if `d(D) > 0`), and its quantitative forms:
  the bound through `b*(y)`, the finitely many orbits that carry the heavy points, and, with
  Mazur, that `d(P(a))` is small exactly when `m(a)` is large. Densities are not countably
  additive, so none of this is formal: a decreasing chain of trees with empty intersection
  could a priori keep a fixed density, and some analytic input is needed.
* *What it does not give.* An upper bound for `d(P(a))` in terms of `a` alone that tends to 0
  is, given Mazur's theorem, equivalent to the absence of unbounded orbits. Corollary 65 is a
  bound of the other kind, and its rate `(log m(a))^{-A}` is far from what is measured.
* *Cycles.* For `a` on a cycle other than that of 1, `P(a)` is the basin of the cycle and
  `m(a)` its least member, which lies above the range of the verification (about `2^71`).
  Corollary 65 bounds the density of the basin by `C_A (log m(a))^{-A}`, which says nothing
  numerically because `C_A` is not computed, and does not conflict with the positive density
  that Mazur's theorem gives it; Corollary 66 concerns `a -> infinity`, which a cycle does not
  reach.
* *The rate.* The natural guess is `d(P(a)) <= C m(a)^{-1+eps}`. A 3-adic heuristic supports
  it: the largest Syracuse atoms modulo `3^k` sit at the class of `-1`, and `a = 2 * 3^k - 1` is
  reached from `2^{k+1} - 1` by `k` steps of valuation 1, so `m(a) <= 2^{k+1} - 1`, about
  `a^{0.63}`, while the octave law predicts `d(P(a))` of the order `2^{-k}`, that is `1/m(a)`
  (the hub `1062881 = 2 * 3^12 - 1` below has `m(a) = 4255 < 8191`). A proof would need the
  pointwise control of the Syracuse random variables at the finest scale that the remark
  after Corollary 55 says the mixing theorems do not give.
* *Measured* (`src/tree_mass.c`, `src/least_ancestor.c`, `src/least_ancestor.py`; random
  starts of 61, 65 and 69 binary digits, `10^8` for the octave `[2^20, 2^21)` and `5 * 10^7`
  for `[2^24, 2^25)` and `[2^28, 2^29)`, each orbit followed down to 256; the least ancestor
  of every odd `a` of the octave by a sweep). The sums of the estimated `d(P(a))` over the
  three octaves are `2.3927`, `2.3999` and `2.4074` (the deficit of the remark after
  Corollary 55, tending to `1/delta = 2.4094`), and the means of `a d(P(a))` over the `a`
  prime to 3 are `10.36`, `10.39` and `10.42`, against `3/ln(4/3) = 10.43` for the mean of
  `rho = 1` on the units. Pointwise, at `2^20`, `x = a d(P(a))` approaches the octave law's
  `y = (3/ln(4/3)) rho_k(a)` slowly as `k` grows past `log3 a` (option `--rho` of the script):
  the correlation of `x` and `y` over the units is 0.69, 0.72, 0.76, 0.80, 0.83 and the
  relative difference `sqrt(mean (x - y)^2 / mean x^2)` is 0.68, 0.65, 0.62, 0.57, 0.53 for
  `k = 13, ..., 17` (the sampling error of the latter is about 0.013); at the largest hub,
  `a = 2017817` with `x = 5199`, `y` rises from 744 at `k = 13` to 3758 at `k = 17`. In terms of
  the least ancestor the picture does not depend on the height. The mean of `m(a) d(P(a))`
  over the units with a given ratio `a/m(a)` is the same in the three octaves:

  | `log2(a/m(a))` | units at `2^20` | at `2^24` | at `2^28` | mean `m(a) d(P(a))` at `2^20` | at `2^24` | at `2^28` |
  |---|---:|---:|---:|---:|---:|---:|
  | 0 (`m(a) = a`) | 103819 | 1660962 | 26575262 | 3.14 | 3.13 | 3.13 |
  | (0, 1) | 160827 | 2572888 | 41164507 | 4.53 | 4.53 | 4.53 |
  | [1, 2) | 67352 | 1077326 | 17243187 | 5.76 | 5.77 | 5.77 |
  | [2, 3) | 12978 | 208515 | 3329757 | 7.74 | 7.71 | 7.71 |
  | [3, 4) | 3388 | 54110 | 864054 | 8.70 | 8.85 | 8.82 |
  | [4, 6) | 1097 | 17565 | 283800 | 8.99 | 9.02 | 8.99 |
  | [6, 8) | 58 | 994 | 16884 | 8.44 | 10.15 | 9.89 |

  The medians agree as well (2.35, 3.59, 4.78, 7.06 at `2^20` and 2.29, 3.52, 4.75, 7.01 at
  `2^24` in the first four rows). The largest values of `m(a) d(P(a))` are 42.4 at `2^20` and
  61.7 at `2^24`; the sampling error of a single estimate is about 9% at `2^20` and 54% at
  `2^24` in the first row, so the maxima at the larger heights mostly measure the noise.
  The share of the visit mass (the sum of `d(P(a))` over the octave) carried by the `a` with
  `a/m(a) > 2^t` is also the same at every height:

  | `t` | 0 | 1 | 2 | 3 | 4 | 6 | 8 |
  |---|---:|---:|---:|---:|---:|---:|---:|
  | `2^20` | 0.910 | 0.614 | 0.324 | 0.174 | 0.088 | 0.018 | 0.006 |
  | `2^24` | 0.911 | 0.616 | 0.326 | 0.176 | 0.089 | 0.021 | 0.004 |
  | `2^28` | 0.911 | 0.617 | 0.329 | 0.179 | 0.093 | 0.024 | 0.006 |

  It falls by about half for each unit of `t`. This is the rate at which an orbit climbs
  `t` binary digits above its start: `2^{-theta t}` with `theta = 1`, the root of
  `3^theta = 2^{1+theta} - 1` for the walk of the valuations. At the top it is cut off at
  `a/m(a)` about `y/b*(y)`. The 61% at `t = 1` says where the least ancestors of the visited
  points lie, not how a visiting orbit arrives: an orbit from far above can reach a hub without
  going below `y`. That most visits come after a fall below `y` is the measurement of the
  remark after Corollary 55 (58% at `2^20`), with which this is consistent.
* *The ratio sorts the points by Tao's density.* In each class of `a/m(a)` the mean of
  `a d(P(a))` is the octave law's value for the mean of `rho_k`: at `2^20` and `2^24`, with
  `k = 14`, the mean of `rho_14(a)` is 0.314, 0.667, 1.55 and 4.99 for `log2(a/m(a))` equal to
  0, in `(0, 1)`, in `[1, 2)` and in `[2, 4)`, and the ratio of the mean of `a d(P(a))` to it is
  10.0, 10.0, 10.0 and 10.5 (at `2^20` with `k = 17`: 10.1, 10.1, 10.1, 10.4; `3/ln(4/3) = 10.43`). So the
  law of `m(a) d(P(a))` given `a/m(a)` is, in the mean, the octave law read through the least
  ancestor: a point with a large `rho(a)` has many short climbs into it from below, and so a
  small least ancestor. The share of the units with no smaller ancestor is 0.297 at the three
  heights. The random 3-adic model of the backward tree gives 0.295: a point `a = 2 mod 3` has
  the smaller predecessor `(2a - 1)/3`, and a point `a = 1 mod 3` has no smaller ancestor
  exactly when the branching walk of its predecessors, with steps `e - log2 3` (`e` even or
  odd as the residue modulo 3 of the node is 1 or 2, no children for residue 0, residues
  uniform), never goes below its start, which has probability 0.589 in the model.
* *The largest trees sit on the orbits of path records.* `b*(2^20) = 4255`, and the five
  largest `d(P(a))` of `[2^20, 2^21)`, between `0.0023` and `0.0026`, are at points of the orbit of 4255,
  whose odd points climb to 2270045 (its T-orbit to 3405068); the next three are on the orbit
  of 4591, the next path record.
  In `[2^24, 2^25)` (`b*(2^24) = 26623`) the largest, about `0.00055` and `0.00049`, are on
  the orbits of 31911 and 26623, and in `[2^28, 2^29)` (`b*(2^28) = 77671`, the least `m(a)`
  of the octave) on those of 113383, 138367 and 77671; all of these are path records (the
  odd `b` whose orbit climbs higher than that of every smaller odd start). The largest
  `d(P(a))` of the octave `[y, 2y)` is `2.65`, `2.23` and `2.27` times `y^{-1/2}` at the three
  heights, and 11.0, 14.5 and 10.7 times `1/b*(y)`. So Corollary 66 (a) bounds the right
  quantity, with a much weaker rate. In the random-walk model of Lagarias and Weiss
  (Ann. Appl. Probab. 2, 1992) the largest point of the orbit of `n` is at most `n^{2+o(1)}`,
  with the exponent 2 attained infinitely often. That would make `b*(y) = y^{1/2+o(1)}`, and
  the largest `d(P(a))` of `[y, 2y)` would be `y^{-1/2+o(1)}`, as measured. In the data,
  `b*(y)` is `y^{0.60}`, `y^{0.61}` and `y^{0.58}`.
* A hub carries much more than the tree of its least ancestor (`d(P(4255))` is about
  `0.00067`, sampled the same way, against `0.0026` for its largest hub): it collects the trees of all the
  points that the orbit of 4255 passes before it.

## Where two independent orbits meet

The last section looks at one tree at a time. Two random starts look at two trees at once:
their orbits either meet, and coincide from then on, or never meet. This section gives
exact identities for where they meet, in terms of the densities of the trees, and an
equivalent form of the conjecture, given Mazur's theorem, as a statement about pairs. It
also gives measurements.

Notation. For odd `x` let `O(x)` be the set of the odd points of its orbit (`x`, `Syr(x)`, ...).
For odd `x, y` let `c(x, y)` be the first point of the orbit of `y` that lies in `O(x)`, and
infinity if there is none. If `c = c(x, y)` is finite, then `O(x) ∩ O(y) = O(c)`. A common
point lies on the orbit of `y` at or after `c`, so it is in `O(c)`; and `O(c)` is in both
orbits. When `c` lies on a cycle of length greater than 1, `c(x, y)` and `c(y, x)` can differ;
nothing below depends on that. For a set `W` of pairs of odd numbers, its *pair density* is the
limit of `#(W ∩ [1, x]^2)/(x/2)^2` when it exists, and its lower and upper pair densities are
the lower and upper limits. For sets `A`, `B` with natural densities, `A × B`
has the pair density `d(A) d(B)`. For odd `a`, `Pred(a)` is the set of the odd `p` with
`Syr(p) = a`. It is empty for `a = 0 mod 3`, and otherwise it is
`{(2^j a - 1)/3 : j >= 1, 2^j a = 1 mod 3}`.

**Lemma 68 (where two orbits meet).** Let `a` be odd and not on a cycle.

(a) `d(P(a)) = sum_{p in Pred(a)} d(P(p))`.

(b) The pairs with `c(x, y) = a` have the pair density
`d(P(a))^2 - sum_{p in Pred(a)} d(P(p))^2`.

(c) For every finite set `I` of odd numbers, the mean of `#(O(x) ∩ O(y) ∩ I)` over pairs,
that is, the pair density of the pairs counted with this weight, is
`sum_{a in I} d(P(a))^2`. Every point is allowed here, cycles included.

The same holds for `a = 1` with the predecessor 1 left out of `Pred(1)`.

*Proof.* (a) The orbit of a member of `P(a)` passes `a` once, because `a` is not on a cycle.
So `P(a)` minus `{a}` is the disjoint union of the sets `P(p)`, `p in Pred(a)`: an orbit
through `a` that does not start there enters it from exactly one odd point. Each of these
sets has a natural density (Theorem 32 with the remark on sets invariant above a
threshold). Let `R_Q` be the union of the `P(p)` with `p > Q`. It is `P(a)` minus `{a}` and
minus finitely many disjoint sets with densities, so it has a density, and by finite
additivity `d(P(a)) = sum_{p <= Q} d(P(p)) + d(R_Q)` for every `Q`.

Let `z_Q` be the least `m(p)` over the `p in Pred(a)` with `p > Q`. An odd `b` lies in `P(p)`
for at most one `p in Pred(a)`. So for every `B` at most `B` of the `p` have `m(p) <= B`, and
`z_Q -> infinity` as `Q -> infinity`. Take `Q` with `z_Q > a`, and let `N` be in `R_Q`, say in
`P(p)`. The points of the orbit of `N` up to `p` are members of `P(p)`, so they are at least
`m(p) >= z_Q`, and the next point is `a < z_Q`. So `N >= z_Q` and `Pass_{z_Q}(N) = a`, that is,
`R_Q` is contained in `G_{z_Q}({a})`. Theorem 64 gives
`d(R_Q) <= C_A (log z_Q)^{-A} + C 2^{10 (log2 z_Q)^{1/2}}/z_Q`, which tends to 0.

(b) The pairs with `x = a` or `y = a` have pair density 0. Let `x, y != a`.

* If `x` and `y` are in `P(a)` and enter `a` from different predecessors, then `c(x, y) = a`.
  Suppose instead that an earlier point `w` of the orbit of `y` were in `O(x)`.
  * If `w` came before `a` on the orbit of `x`, the two orbits would coincide from `w` on
    and enter `a` from the same point.
  * If `w` came after `a`, then `a` and `w` would each be on the orbit of the other, and `a`
    would be on a cycle.
* If they enter `a` from the same `p`, then `p` is a common point before `a`.

And `c(x, y) = a` forces `x` and `y` into `P(a)`. So, up to a set of pair density 0, `{c = a}`
is `P(a)^2` minus the disjoint union of the `P(p)^2`. The pairs of the `P(p)^2` with `p > Q`
lie in `R_Q^2`, whose pair density is `d(R_Q)^2`. So the lower pair density of `{c = a}` is at
least `d(P(a))^2 - sum_{p <= Q} d(P(p))^2 - d(R_Q)^2`, and its upper pair density is at most
`d(P(a))^2 - sum_{p <= Q} d(P(p))^2`. Let `Q -> infinity`; `d(R_Q) -> 0` by (a). (In fact the
identity `1[c(x, y) = a] = 1_{P(a)}(x) 1_{P(a)}(y) - sum_p 1_{P(p)}(x) 1_{P(p)}(y)` holds for
every pair, `x = a` or `y = a` included.)

(c) `#(O(x) ∩ O(y) ∩ I)` is the finite sum over `a` in `I` of `1_{P(a)}(x) 1_{P(a)}(y)`.

For `a = 1` the same arguments apply to the first visit to 1. The point before the first
visit is never 1. In (b), a common point `w` after the first visit of the orbit of `x` to 1
would be 1 itself, and it cannot come before the first visit of the orbit of `y` to 1. ∎

**Corollary 69 (the conjecture as a statement about pairs).**

(a) For every invariant set `G`, no pair in `G × G^c` has orbits that meet. So the set of
the pairs whose orbits meet has upper pair density at most `1 - 2 d(G)(1 - d(G))`.

(b) The pairs whose orbits meet have pair density 1 if and only if `d(P(1)) = 1`, given
the positive lower density of `P(1)` from Mazur's theorem. Given Mazur's theorems this is
the conjecture.

(c) Let `z` be such that every odd number below `z` has an orbit that reaches 1. By the
verification this holds for every `z` up to about `2^71`. Then the pairs in `P(1)^2` that
meet at a point at least `z` have the pair density

    F(z)  =  sum_{p >= z > Syr(p)} d(P(p))^2  -  sum_{1 < a < z <= Syr(a)} d(P(a))^2,

the net flux of squared tree densities down across the level `z`. The pairs that meet below
`z` have the pair density `d(P(1))^2 - F(z)`.

*Proof.* (a) If the orbits of `x` in `G` and `y` not in `G` met at `c`, then `c` would be in
`G` (forward invariance from `x`) and the orbit of `y` up to `c` as well (backward
invariance), so `y` would be in `G`.

(b) Apply (a) to `G = P(1)`: if the pairs meet with pair density 1, then
`d(P(1))(1 - d(P(1))) = 0`, and `d(P(1)) > 0`. Conversely, all pairs in `P(1)^2` meet.

(c) The pairs that meet below `z` meet at a point of `P(1)`, so they lie in `P(1)^2`, and
`{c < z}` is the disjoint union of the finitely many sets `{c = a}`, `a < z`.

1. Every `a < z` other than 1 is on no cycle, since its orbit reaches 1. So Lemma 68 (b)
   applies, and the pair density is
   `sum_{a < z} d(P(a))^2 - sum_{p != 1, Syr(p) < z} d(P(p))^2`, where multiples of 3 have
   density 0.
2. The second sum converges, since `sum_{p in Pred(a)} d(P(p))^2 <= d(P(a))` by
   Lemma 68 (a).
3. Its terms with `p < z` cancel the terms with `1 < a < z` and `Syr(a) < z` of the first sum.
4. What remains is `d(P(1))^2 - F(z)`. ∎

Remarks.

* *What is new, and what is not.* Lemma 68 (a) is countable additivity of densities at a
  branch point of the tree. The remark after Corollary 67 says that densities are not
  countably additive in general. Here Theorem 64 supplies the analytic input, through the
  least ancestors of the predecessors. Corollary 69 (b) restates the conjecture and proves
  nothing about it. Its content is that the two-tree picture of the handoff (the tree of 1
  and the tree of an exception) is a statement about one quantity, the lower pair density of
  `{c = infinity}`. Every pair of disjoint invariant sets `G`, `G'` of positive density
  contributes at least `2 d(G) d(G')` to it. Lemma 68 (b), in the form
  `P(c = a) = sum_{p != p'} d(P(p)) d(P(p'))`, is the Syracuse and density form of the merge
  identity of Lemma 14 of `notes/first-passage.md`: pairs that first meet at a point come in
  through two different predecessors.
* *What would suffice.* `P(c >= z) -> 0` as `z -> infinity`, for all pairs, with
  `c = infinity` counted as `c >= z`, is equivalent to pair density 1 for the meeting pairs,
  hence, given Mazur, to the conjecture. The data suggest `O(1/z)`. This is related to, but
  not the same as, the coalescence statement of `notes/first-passage.md`: that one concerns the
  same first passage below `Y`, uniformly in the height of the starts (see the measurement
  below). Theorem 64 gives neither, for two reasons. Even for meetings before the first
  passage below `z` it bounds `sum_p d(G_z(p))^2` only by `C_A (log z)^{-A}`. And a pair can
  meet above `z` after both orbits have been below `z`; the rise back above `z` is the same
  obstacle as in Theorem 58.
* *Measured* (`src/meet_pairs.c`, `src/pred_split.c`; random starts of 61 binary digits,
  `6.45 * 10^8` pairs for the meeting points and the tail, `4 * 10^7` for the octave table).

  The meeting point is 5 for 44.5% of the pairs, 1 for 11.9% and 11 for 10.5%; then come
  91 (3.2%), 29, 911, 47, 23, 35, 17 and 13. (`src/meet_pairs.c` tracks a fixed list of
  points that leaves out 35; its share, 1.475%, is from a full histogram of `10^7` pairs in the
  review.) Lemma 68 (b), evaluated with densities sampled from `2 * 10^7` single orbits, gives
  the same values to within `10^{-4}`:

  | `a` | measured | from Lemma 68 (b) |
  |---|---:|---:|
  | 5 | 0.44547 | 0.44555 |
  | 1 | 0.11854 | 0.11845 |
  | 11 | 0.10476 | 0.10478 |
  | 91 | 0.03224 | 0.03219 |
  | 911 | 0.01878 | 0.01879 |

  The agreement is automatic in part. Lemma 68 (b) integrates an identity that holds pair by
  pair, so it holds exactly for uniform starts in any finite block. The table checks the two
  programs and the sampling, not the passage to densities, which is where Theorem 64 enters.
  The values are proportions at 61 binary digits, not densities. At 91 digits
  `P(c = 1) = 0.11876 ± 0.00003`, and the formula follows the shift (0.11874), the slow ripple
  of raw proportions of the section on invariant sets.

  The tail is close to `C/z`. The mean of `z P(c >= z)` over `z = 2^{i/16}` in the blocks
  `[2^11, 2^14)`, `[2^14, 2^17)`, ..., `[2^23, 2^26)` is 9.8, 10.4, 11.0, 10.8 and 11.0; 215 pairs
  remain at `2^25` and 100 at `2^26`. An independent seed with `1.5 * 10^8` pairs gives 9.80,
  10.40, 10.95, 10.49 and 10.40, which shows the noise in the top blocks. Within a block the
  value oscillates by about 5% (9.6 at `2^13`, 10.6 at `2^15`, 11.4 at `2^18`). Four runs of
  `2.5 * 10^7` pairs at 91 binary digits give 9.82 ± 0.02, 10.40 ± 0.06 and 11.13 ± 0.18 in the
  first three blocks; above `2^20` they have too few pairs to test anything. So two random
  orbits meet at height `z` or above with probability about `11/z` from `2^17` on, as far as
  the data go. How well that excludes a power `z^{-1+eps}` depends on the estimator:
  * the ratio of the block means at `2^23` and `2^17` gives `eps = 0.00 ± 0.012`;
  * a pure power fitted to `[2^17, 2^25]` gives `0.037 ± 0.004`, because of a bump at
    `2^18`-`2^19` (11.35 and 11.43, against 10.54 at `2^17` and 10.73 at `2^20`).

  So the data do not fix `eps` to better than a few hundredths. A drift of that size from
  `2^11` to `2^17` is visible and is presumably pre-asymptotic, and slowly varying factors such
  as `(log z)^{0.2}` are not excluded.

  Where the constant comes from, heuristically. By Lemma 68,
  `P(c = a) = sum_{p != p'} d(P(p)) d(P(p'))` over pairs of distinct predecessors of `a`. Make
  three assumptions:
  * write `d(P(p))` as `phi(p)/p`, with `p_j = (2^j a - 1)/3` about `2^j a/3`;
  * let the `phi(p_j)` be independent with the mean `phi_odd = (2/3)(3/ln(4/3)) = 6.95` of
    `a d(P(a))` over the odd numbers (that mean gives the octave sum `1/delta`);
  * use the admissible `j`: odd for `a = 2 mod 3`, even for `a = 1 mod 3`.

  Then `a^2 P(c = a)` has the mean
  `phi_odd^2 ((sum_j 3/2^j)^2 - sum_j 9/4^j)`. That is `1.6 phi_odd^2` and `0.4 phi_odd^2` in the
  two classes, `phi_odd^2` on average over the units. Summed over the units above `z` this gives
  `phi_odd^2/(3z) = 16.1/z`, against the measured `11/z`.

  The model ignores the residues of the predecessors. Since `p_{j+2} = 4 p_j + 1`, along the
  admissible `j` the residues modulo 3 run through 0, 1, 2 periodically: every third
  predecessor is a multiple of 3, whose tree has density 0, and the octave law gives the class
  2 mod 3 twice the mean of the class 1 mod 3. The review replaced the single mean by the octave
  law's class means `mu rho_k(p mod 3^k)`, `mu = 3/ln(4/3)`, with the `phi` otherwise
  independent (`src/constant_heuristic.py`). The constant becomes 11.51 for `k = 1`, 11.15 for
  `k = 2` and 11.22 to 11.27 for `k = 3` to 5. That is the measured 11 with no free factor. So
  the factor 0.68 between the naive model and the data is the 3-adic class structure that the
  octave law already contains; what is left is a factor of about 0.98. This fits the
  explanation modulo 9 that `notes/first-passage.md` gives for the negative dependence, factor
  0.58 to 0.81, between the two feeds of a branch point of the map `T`.

  A related quantity is the probability that the two orbits have the same first odd point
  below `z` (`src/first_passage_pairs.c`, `2 * 10^8` pairs). By Theorem 64 it is at most
  `C_A (log z)^{-A}`. Measured, `z` times it is 5.6 to 6.1 for `z` from `2^6` to `2^17`, and 6.0
  to 6.4 from `2^17` to `2^22`, where 306 pairs remain. This is the Syracuse form of the second
  moment of `notes/first-passage.md`, whose normalized value 3.03 for the map `T` corresponds
  to `6.06/z`. That note names a bound `O(1/z)` for it as the input that would give its descent
  theorem a power rate. It differs from `P(c >= z)`:
  * a pair with the same first passage may meet at that point, below `z`;
  * a pair may meet above `z` after one orbit has been below it.

  The mean number of common points in an octave, `y sum_{a in [y, 2y)} d(P(a))^2`, can be
  measured pair by pair through Lemma 68 (c), and split by where `c` lies:

  | `log2 y` | 12 | 14 | 16 | 18 | 20 | 22 | 24 |
  |---|---:|---:|---:|---:|---:|---:|---:|
  | total | 48 | 108 | 109 | 120 | 149 | 136 | 167 |
  | `c >= 2y` | 10 | 12 | 11 | 14 | 12 | 12 | 17 |
  | `c` in `[y, 2y)` | 12 | 17 | 14 | 19 | 19 | 22 | 12 |
  | `c < y` | 25 | 78 | 83 | 87 | 118 | 101 | 138 |

  Only the even octaves are shown. The odd ones give the totals 81, 125, 97, 114, 139 and 160
  at `2^13`, `2^15`, ..., `2^23`, so the total is not monotone (125 at `2^15`, 109 at `2^16`, 97
  at `2^17`); the hub octaves `2^10` and `2^11` give 454 and 938. From the spread of four seeds,
  the totals are uncertain by about ±5, ±8 and ±14 at `2^20`, `2^22` and `2^24`. At `2^20` the
  total agrees with the 148 of the measurement after Corollary 67.

  The row `c >= 2y` is about 12. That is somewhat below 13.3, the product of `1/delta` and the
  probability, about `5.5/y`, that `c >= 2y`; the octave law's `1/delta` is for an orbit that
  starts far above the octave. At these heights most of the sum, and its increase, are in the
  last row: pairs that meet below the octave and whose common orbit then climbs into it. If
  `P(c >= z) = O(1/z)` and the upper half of the octave law hold (neither is proved), the first
  two rows stay bounded, and the divergence of Corollary 67 must come from the last row.

  Heuristically: suppose `c` lies in `[u, 2u)` with probability about `5/u`, and an orbit
  climbs from `u` to `y` with probability of the order `u/y` (the rate `2^{-theta t}`,
  `theta = 1`, of the visit shares in the last section). Then every octave below `y` contributes
  `O(1/y)`, and `y sum d(P(a))^2` grows like `log y`. This assumes that where `c` lies and
  whether its orbit climbs are independent, which is doubtful: meeting points concentrate on
  hubs. With `k` tied to `log3 y`, which Corollary 67 does not do, its lower bound has the same
  order; by Proposition D of `notes/predecessor-constant.md`, `<rho_k^2>_k` grows at least
  linearly.

## What this does and does not give

* Theorem 22 and its corollaries up to Corollary 29 say nothing about reaching 1. They
  concern descent to the natural floor of the window times a factor that may grow
  arbitrarily slowly. The section on invariant sets says something about the set of the
  integers that reach 1, but not that it is large.
* The constants `C_A` are not computed. They contain the constants of Proposition 7.3 of
  the paper, which are not explicit there. The explicit statements of
  `notes/first-passage.md` (Theorem 8, Theorem 12, `src/descent_bound2.py`) keep their
  value for that reason: they are the only ones here with numbers.
* The rate is `B^{-A}` for every `A`, inherited from the `n^{-A}` of Proposition 7.3. The
  heuristic rate is exponential in `B`, and for `B >= C log h` Corollary 13 of
  `notes/first-passage.md` already gives a rate `2^{-cB}`. What is new here is the range of
  small `B`.
* Corollary 26 is about the distribution function of the number of steps, with an error
  `o(1)` that is not quantified. It does not give the local statement that the handoff's
  band average needs (`P(r = R) <= C/sqrt(h)` on a window); Corollary 29 gives a local bound
  of that order for the sum of the valuations at a fixed number of steps, which is a
  different quantity. Theorem 47 is a local statement for `r` itself, on dyadic blocks,
  but in the mean over the scale: it gives `P(r = R)` on the block at `2^Lambda` for all
  `Lambda` outside a set of small measure, not for every block, and with no rate.
  Measured, the `L^1` error is still 14% of the mass at the level 140, most of it a
  displacement of the bell by `3.6`.
* Theorem 46 ties the reciprocal sums of the levels to the density, for every tree. It
  does not bound the density from below: with the density unknown, the limit of `W_j(1)`
  is unknown too. The mean of the measured `W_j(1)` over the levels 130 to 150 is within
  `10^{-4}` of `(1/2) ln(4/3)` (its sampling error is `2 * 10^{-5}`; the cut at `2^126`
  removes about `5 * 10^{-5}` by the reviewer's estimate), and the single levels are within `3 * 10^{-4}` (their sampling
  error is `10^{-4}`); that is what density one predicts, and it proves nothing.
* Proposition 49 moves the three counts of the handoff into one window and costs less
  than the target of the missing estimate. It does not bound the shortfall. Corollary 50
  shows that with true fates the shortfall is the imbalance between the even and the odd
  members of a window. Measured for the orbits through 7 and through 5 at windows of
  length 64, its mean is `1.1/sqrt(K)` and `0.4/sqrt(K)` at `K >= 4096` binary digits,
  roughly in proportion to `d (1 - d)` for the density `d`, with no further decay up to
  `K = 65536`. The constant falls with the length of the windows, and the lengths that
  the handoff uses at the larger heights were not reached. So the measurements give no
  sign that the missing estimate holds for every tree, and they do not show that it
  fails for one. If the handoff's Steps 2 to 5 are valid (not verified here), it cannot
  hold both for a set of density strictly between 0 and 1 and for its complement,
  because then both would have density one.
* Corollary 52 is a criterion and not a bound: nothing here bounds the point masses of
  the Syracuse random variables from below at the scale `3^{-n}`.
* Theorem 54 is one-sided, and it is about the trees of an octave together. It does not
  say that any single tree is large, and it does not say that the tree of 1 is: the
  roots of an octave that lie in the tree of 1 have subtrees that add up to the mean
  number of visits of the orbits that reach 1, which Theorem 54 does not separate from
  the others. The opposite inequality is, for the counts cut off at `M`, the statement
  that the unbounded orbits have density zero (Corollary 59), and nothing here proves
  that.
* Theorem 62 and Corollary 63 use the pair estimate (PE), which is proved in
  `notes/pair-chain.md`; they are not effective: the proof says nothing at any height
  that can be reached. They do not bound any density. What they say is negative for one
  kind of approach: in the limit, the mean number of points in an octave, in a residue
  class modulo a power of 3 and cut off at any `M`, is the same per member for every
  invariant set of bounded orbits that has positive density (Theorem 62 (e)), so no
  statistic of this kind can tell the tree of 1 from another tree. `notes/pair-chain.md`
  (Corollaries 4 and 6) has the same conclusion for windows of consecutive integers, and
  the one positive form of it: density one would follow from a start that reaches 1 in
  every run of a bounded number of consecutive integers.
* Theorem 58 does not show that any orbit is bounded. It says that two open statements
  are one: the octave law for cut-off counts, and `d(D) = 0`. Corollary 59 (c) and (d)
  are about the orbits that are bounded, for almost all `N`, with rates that are not
  computed. All cycles are treated alike: nothing in that section distinguishes the tree
  of 1.
* Corollary 34 turns the handoff's hit fraction on a dyadic block into `d_1 Phi(w)` up to
  `o(1)`. It does not say that `d_1 = 1`, or even that `d_1 > 0`. Theorem 32 reduces
  `d_1 >= 1 - eps` to a finite verification, but with constants that are not computed, and
  with an error term that is known to be of order 1 at every height that can be verified
  (section "Invariant sets"). The slow oscillations described after Corollary 34 are not
  the obstruction: they affect the raw proportion, and the average of Theorem 32 removes
  them.
* The rate of Theorems 41 and 43, `(log x)^{-1/28.6}` and `(log x)^{-0.0375}`, is very
  slow, and its constant is not computed. It is a bound for all invariant sets at once; for such a bound the exponent
  cannot exceed `1/2` by this kind of argument (last remarks of that section). Nothing
  here says how fast the density of one given set, such as the tree of 1, is approached.
* The hypothesis `P(alpha)` of `notes/first-passage.md` is not proved by this. Theorem 22
  makes it unnecessary for the descent statement. Whether two members of a window share the
  pair (odd steps, ticks) at the first passage below the floor with probability
  `O(1/sqrt(k))` is a statement at margin `B = O(1)`, where the comparison above has an
  error of order 1.
* For the handoff: the window average of its Section 4 needs, for a window, a bound on
  the members that fail to come down. Corollary 23 gives that for every window with any
  slowly growing margin, where before it needed the margin `(log H)^p`, `p > 9.9911...`.

## How it was checked

* `src/check_handoff.py`, checks N14 to N20.
  N14: the conditional product formula of Section 7.1 of the paper, value by value of the
  pair sums (this is what lets the weight of Lemma 19 through), and the reduction used for
  odd `p`. N15: identities (1), (2), the splitting of `X_n` at a prefix sum, injectivity and
  the mechanism of Lemma 18. N16: Lemma 21 end to end in exact arithmetic on small cases:
  the set identity of step (ii), the counts of step (i), the tilt formula of step (vii), and
  the inequality of the lemma itself with its constants. N17: the comparison that is new in
  Proposition 30 (the model of Lemma 21 against an untilted start after `m` steps), within
  `18/K`; at `K = 512` the distance found is `10^{-5}`. N18: Lemma 37 for point masses,
  among them a multiple of 3, and for arbitrary laws of the residue. N19: the finite
  ingredients of Lemma 40, namely the two variation identities for the law of a sum of
  geometric variables (exactly, `n <= 40`), part (b) on 400 sets, and the covering by
  multiples of `log2 3` for 206 values of `Q` up to 3000, and D(13.3) for `j <= 2 * 10^6`.
  N20: the finite ingredients of Lemma 42 and Theorems 43 and 44, namely the tail of the
  variation (exactly, `n <= 40`), the two difference formulas on exact solutions `e^{sL}`,
  the exponent recursion, and the difference formula for averages over a binary digit on
  step functions (exactly); it also evaluates the inequality of Lemma 42 on the 302
  solutions with `j <= 3000` and `||j theta|| <= 0.05`, which come within a factor 4 of the
  bound. For N16 to N20 changes to the formulas were tried; those that are detected and
  those that are not are listed in the file.
* `src/joint_mix.py`: the joint law of the offset modulo `3^n` and of the sum, exactly, for
  `n <= 11`. Conditioned on the sum being `2n`, the oscillation between the scales `3^{n-1}`
  and `3^n` is 0.34, 0.25, 0.20, 0.18 for `n = 5, 8, 10, 11`; unconditioned it is 0.30, 0.21,
  0.18, 0.16. So at these sizes the law for a fixed sum is mixed about as well as the
  unconditioned one. Both decrease slowly; sizes that can be enumerated are far from the
  range where Theorem 20 has content.
* `src/stages.c`: the prediction of Lemma 21 that can be tested, namely that the sums of
  the valuations over successive stages are independent with the laws `p_n`, beyond the
  point where the binary digits of the window are used up. For all odd `N` of a window
  `2^h` and three stages of `n_1, n_2, n_3` Syracuse steps (in total about `2 (n_1 + n_2 +
  n_3)` halvings, against `h` free digits):

  | window | stages | distance of stage 2 from `p_n` | of stage 3 | joint law from the product |
  |---|---|---|---|---|
  | `2^24` at `2^24` | 9, 7, 5 | 0.006 | 0.023 | 0.121 |
  | `2^24`, random 54-bit start | 9, 7, 5 | 0.005 | 0.025 | 0.112 |
  | `2^24` ending at `2^54` | 9, 7, 5 | 0.012 | 0.037 | 0.116 |
  | `2^28` at `2^28` | 11, 8, 6 | 0.003 | 0.018 | 0.072 |
  | `2^28`, random 58-bit start | 11, 8, 6 | 0.002 | 0.010 | 0.064 |
  | `2^28` ending at `2^58` | 11, 8, 6 | 0.006 | 0.013 | 0.069 |
  | `2^32`, random 60-bit start | 12, 10, 8 | 0.001 | 0.011 | 0.049 |

  (Distances are sums of absolute differences. A control with all stages inside the free
  digits, `2^24` and stages 3, 3, 2, gives 0.002 for the joint law, which is the sampling
  error.) The agreement improves with the size, for the three kinds of window alike.
* **Independent review of Lemma 18, Lemma 19, Theorem 20 and of T1 to T3 against the
  paper** (own code, nothing from this repository). Result: no error in the three proofs,
  given T2 and T3; T1, T2, T3 agree with Lemma 2.1, Lemma 2.2 and Section 7.1, Lemma 7.2,
  Proposition 7.3 of the paper; the constants of Theorem 20 are uniform in `m`, `p`, `g_1`,
  `g_2`. Every identity of the proof of Theorem 20 was also tested numerically on truncated
  models (about 19,700 reductions), Lemma 19 exactly on 75 truncated cases. The reviewer
  confirmed that the proof of Corollary 6.3 in the paper does not close near the upper end
  of its range (6.8), built tuples in exact arithmetic for which the integer of its (6.14)
  exceeds `3^n` (`n^{4.95}` times for `n = 3000`, `C_A = 5`), and corrected my description of
  the defect: it is the upper end of the range, not the threshold, and the paper's
  Proposition 1.14 is not affected. Six wording points; all applied. Not checked by the
  reviewer: the proofs of Proposition 7.3 and of Lemma 2.2 in the paper.
* **Independent review of the notation, the model laws, Lemma 21, Theorem 22 and
  Corollaries 23 to 25** (own code, exact arithmetic). Result: no error in the proofs,
  given Theorem 20, T1 and T2. One defect in the statement of Lemma 21: the model term was
  written for all values of the sum, but for values outside `S` the model law need not
  exist. The lemma is now stated with those values as a single state (this also removes a
  term from the bound). Lemma 21 was tested by enumeration on 841 cases with every step
  checked separately and on 300 more in the corrected form, two stages in a row on 13
  windows of `2^16` to `2^23` integers; the hypotheses `S` inside `[n, beta]` and `M' <= n`
  were shown to be necessary. Ten wording points, among them an over-claim (the comparison
  with Corollary 13 of `notes/first-passage.md`, which has the better rate for large `Z`);
  all applied. The reviewer notes, and I agree, that Theorem 22 and its corollaries cannot
  be tested by computation: wherever the conjecture is verified, the exceptional sets are
  empty. Only Lemma 21 has a finite statement that can be tested, and at sizes that can be
  enumerated its oscillation term is of order 1. The theorem rests on Theorem 20 and, through
  it, on Proposition 7.3 of the paper.
* **Independent review of the addendum, Corollaries 26 and 27, Theorem 28, Corollary 29
  and of the corrected Lemma 21** (own code). Result: no error; every proof was followed
  line by line, given T1 to T3, Lemma 18, Lemma 19 and Theorem 20. Lemma 21 in its present
  form was tested on 370 exact cases with each step asserted separately. For Corollary 26
  the reviewer simulated the model (the martingale has mean 1 within the Monte Carlo error
  for `h` up to `4 * 10^7`, the limit law is normal to a distance 0.005 to 0.007) and
  followed real orbits (`h = 1600`, `B = 60`, three kinds of window: 4 to 11 failed
  histories in 3000, where the model gives 8; no violation of
  `k_J - 14B <= kappa_B <= k_J` in about 47,000 cases). The construction in the proof of
  Corollary 29 was run literally on 28,885 cases with `h` up to `1.7 * 10^14` without a
  violated hypothesis of Theorem 28; the tables of this note were reproduced with the
  reviewer's own programs. Nine wording points, among them two in the status paragraph
  (it said "no error that affects a statement" although the statement of Lemma 21 had been
  corrected, and "hit counts" without "on dyadic blocks") and the exponent 9.99 written
  below its threshold 9.9911...; all applied. Not checked by the reviewer: the handoff
  itself, the Petojević and Tamura preprint, and the items taken as given.
* `src/inv_density.c`: the measurements in the sections on invariant sets and residue
  classes. `src/offset_extra.py`: the quantity of Theorem 36 for small `n`, in floating
  point. `Osc_{n,n+e}` of the law of `X_n` modulo `3^{n+e}` is 0.60, 0.36, 0.26, 0.21, 0.18,
  0.16 for `e = 1` and `n = 2, 4, 6, 8, 10, 11`; 1.24, 0.95, 0.77, 0.64, 0.54 for `e = 2` and
  `n = 2, 4, 6, 8, 10`; 1.61, 1.36, 1.15, 0.98, 0.91 for `e = 3` and `n = 2, 4, 6, 8, 9`. It
  decreases in `n` and grows with `e`, as the bound `C_A D_0^e n^{-A}` does; as with
  Theorem 20, these sizes are far from the range where the bound has content.
* **Independent review of the sections "Invariant sets" and "Residue classes"
  (Proposition 30 to Corollary 39)** (own code; the checks of this repository were not
  run). Result: no false statement and no failing step; every use of Lemma 21, Theorem 20,
  Corollary 26 and T3 is covered by what those provide. Four repairs: the table of the
  mean-value differences had two rows computed with a truncated sum (the program now
  computes the sum as defined, and the rows are replaced); a citation of step (vi) of
  Lemma 21 for a bound that needs a direct count; a missing clause "for `h` so large that
  `0.75 B >= L_*`" in the proof of Corollary 33; and, in the table of the average against
  `pi` that was added in response to the review, values that were low by up to
  `2 * 10^{-5}` because the program ignored the scales below `2^6` (corrected; the two
  programs now agree to `2 * 10^{-6}`). Seventeen wording points. The important ones were
  over-claims around the measurements: a sentence that read as a statement about the
  density of the orbits through 5, where only the proportion below `2^28` is known; the
  claim that the slow oscillations prevent reading the density from an initial segment
  (the reviewer pointed out that the average of Theorem 32 annihilates every bounded
  oscillating solution, and measured it); and, in my first correction of that claim, the
  sentence that the unknown constants are the only obstruction (the reviewer computed
  that the error term of Corollary 31, as proved, is at least 0.63 up to 1.6 million
  binary digits; reproduced here with the reviewer's program). Also: the displayed count
  of Theorem 38 lost a factor `3^k` against its own proof (sharpened), and "answers
  Problem 14.6" was more than can be said without constants (now "bears on"). Tested by
  the reviewer: Proposition 30 on 1995 exact cases with every intermediate inequality (the
  distance `||P_2^S - Q||` never exceeded 0.028 of its bound `18/K`); Lemma 37 on 3900 exact
  cases; the remark on thresholds on 480 cases; the bijection of Corollary 39 on 3172
  cases; the identities behind Lemma 35 and Theorem 36 in floating point; the roots, by
  Newton's method and a grid scan; all measurements of the two sections, with an
  independent program; the three steps of "The density a second time" that are this
  note's own. Not checked by the reviewer: T1 to T3 and Lemma 18 to Corollary 27, the
  literature statements, the verification bound `2^71`.
* **Independent review of the section "A rate for the density" (Lemma 40, Theorem 41)**
  (own code). Result: Lemma 40 and Theorem 41 are correct as stated, every inequality
  re-derived, the hypotheses of the cited statements hold where they are used, and the
  constants depend only on `nu`, `c_0` and the imported constants. One repair, in a remark:
  the function offered as an example for the limit of the method was unbounded for
  negative `L` (and a bounded exact solution on the line is constant); it is replaced by
  its truncation at 0, which satisfies the relation up to `2^{-L}/(8 pi j)`, and the
  conclusion stands. Nine wording points: the quotation of Rhin's estimate claimed
  conditions that are not in the text I read (now said, with what survives if the estimate
  needs `H >= H_0`); the formula for the real part of a root is only the leading term; the
  tail of the undershoot is exactly `2^{-m}` and needs no constant (the proof now says
  so); with Rhin's constants the bound of Lemma 40 (c) is below 1 only above `10^45` (now
  said). Tested by the reviewer: both variation identities exactly for `n <= 60`; part (b)
  on 223,633 cases; the covering for every Dirichlet pair with `Q < 1200` and `theta` to 90
  digits; the chain on 28,360 cases; the law of the undershoot by an exact dynamic
  programme; the roots for 23 values of `j`. Not checked by the reviewer: Rhin's paper and
  the Simons and de Weger paper (not reachable), the statements attributed to Petojević
  and Tamura.
* A sixth independent review (a referee with no access to my working, writing its own
  code) read the subsection "Sharper forms": Lemma 42, Theorems 43 and 44, their remarks
  and the table. It found no error and no gap in a proof, and re-derived every inequality.
  Eight points of wording, all applied: that the irrationality of `log2 3` does enter
  Theorem 44, through Theorem 32, to identify the limit (the theorem said that nothing
  about `log2 3` is used); that "the method is exhausted" holds only with D(nu) as the
  only information on `log2 3` and up to a loss in the exponent; a stale "every exponent
  below `1/4`"; two numbers that were values of a leading-order approximation (36% off
  for `j = 12`); the size of `||j theta||` at which a solution limits Theorem 44; the
  name "irrationality exponent" for `nu` (it is `nu + 1` in the usual convention); the
  dependence of `L_*` on `A`; and "the constants grow" (shown only for the constants the
  proofs produce). Tested by the reviewer: the variation and tail identities of the
  negative binomial law exactly for `n <= 60`; the two difference formulas on exact
  solutions to 60 digits, for five roots and `m = 0, ..., 3` (three wrong index
  conventions are detected); both inequalities of Lemma 42 on a function of the
  reviewer's own that satisfies the relation with an explicit error, for `L` up to
  `2 * 10^5` (largest ratio 0.20), and on sums over 834 roots with aligned phases up to
  `L = 10^9` (largest ratio 0.213); all five rows of the table, with a program of its own.
  Not checked by the reviewer: T1 to T3, Proposition 30, Corollary 31 and the renewal
  part of Theorem 32 (taken as given), Rhin's estimate, and the files outside the note.
* A seventh independent review (a referee with no access to my working, writing its own
  programs) read the section "The levels of a tree": Lemma 45, Theorems 46 and 47, their
  remarks and tables. It found no error and no gap in a proof, and rederived the constant
  of Lemma 45, the Abelian argument of Theorem 46 (b) and the four steps of Theorem 47.
  Its findings, all applied: a false sentence in the notation (the block has no odd
  integer also for `0 < Lambda <= log2 3 - 1`; used nowhere); the hypothesis `L_* >= 1`
  missing from the statement of Theorem 46; a misprint (`G` for `V`); three digits of the
  table of `W_j` (`j = 5, 8, 12`, taken from the sampled part, which does not carry six
  decimals) and three entries of the table for Lemma 45 (three-digit values padded with
  zeros); the table for Theorem 47 covered only the `R` within 8 of the centre, and the
  text blamed the remaining deviation on the convergence of Theorem 46, which points the
  other way: the cause is that the level `j` is centred at `j delta + 3.6` and is skew,
  and the `L^1` error of Theorem 47 is still 14% to 15% of the mass at the levels 100 to
  140 (now stated, with a table and the first-moment identity, which is the reviewer's);
  "small against the main term" needed `d(P(a)) > 0`; the claim that a statement for every
  block needs `mu` to have no atoms was not proved; Mazur's preprint was used as a
  theorem; `W_j(1)` is far from its limit up to `j = 46`, not 40; `10^{-5}` for the mean
  of the levels 130 to 150 was more than the sample carries; the extremes of `Psi`. The
  reviewer also pointed to the constant `2/ln(4/3)` of the stochastic models and to
  Pratiher's preprint, both now cited. Tested by the reviewer with its own programs: the
  left side of Lemma 45 exactly for the roots 1, 5, 7, 9, 27, 31, 703 and `Lambda` up to
  28, integer or not (it falls like `2^{-Lambda/2}` throughout); `W_1, ..., W_13` to nine
  digits without sampling; `W_j` up to `j = 160` from its own `3 * 10^8` starts (its
  values and mine differ by 0.9 standard errors in the root mean square); the limit for
  the roots 1, 5, 7, 31, 703; `mu`, its support and `Psi`; all 26 proportions and ratios
  of the table for Theorem 47; `g_j` sampled directly; the elementary bounds of
  Theorem 46 (b); the model. I have recomputed with programs of my own every number of
  the reviewer that is now in the note (`src/levels_profile.py`, check N24, and the
  blocks again for all `R`). Not checked by the reviewer: T1 to T3, Lemma 21,
  Proposition 30, Corollary 31, Theorem 32 and Corollary 34 (taken as given), Mazur's
  preprint, the densities from `bin/inv_density`, starts above `2^126`, and everything
  after that section.
* An eighth independent review (same conditions) read the section "Visits to an
  octave": Lemma 53, Theorem 54 with its seven steps, Corollary 55, the remarks and the
  table. It found no error and no gap in a proof. Its 13 findings are all of wording
  and are all applied: the error `eps_2` of Step 2 depends on the cut-off `M`, and the
  order of the two limits was not said; letters used twice in Steps 4 to 7; two small
  conditions on `h` in Step 3; one clause in the proof of Lemma 53 and the scope of its
  statement; the wording of Corollary 55 (c); the attribution in the opening paragraph
  (Pratiher states the law for all points); the remark "What is not proved" (rewritten);
  the description of the table, which gave no standard errors per class; and the
  deficit at `2^20`, which a larger sample confirms. Tested by the reviewer with its own
  programs: the count of the first steps against the model, the renewal sum, the walk,
  and `2 * 10^6` real orbits per octave (`2.3919, 2.4089, 2.4078` odd points at
  `2^20, 2^30, 2^45`; before the first fall `0.9995, 1.0000, 0.9995`). I repeated the large
  sample with `src/octave.py` (the table of that section). Not checked by the reviewer:
  T1 to T3, Lemma 21, Proposition 30, Corollary 31, Theorem 32 (taken as given), check
  N25, and the other sections.
* A ninth independent review (same conditions) read the sections "The three counts of
  the handoff inside one window" and "The levels of a tree and the Syracuse random
  variables": Lemma 48, Proposition 49, Corollary 50, Proposition 51, Corollary 52, the
  remarks and the four tables. Its verdict: every statement correct as stated, no error
  in a proof. One gap, between Proposition 49 and the summary: the error `e(D)`
  contained `log2(x + L)`, which is not bounded in terms of `L`, so "for every single
  window" did not follow; the reviewer's repair (the terms with `2^k > 3L` together are
  at most 1) gives `log2 L + 4` and is now the proof. Thirteen findings of wording, all
  applied. The two substantial ones: (1) the remark "Two trees inside the same map"
  concluded that the handoff's inequality "is therefore false for the tree of 7". That
  does not follow: the numbers are measurements, they are means over all windows
  (which only bound the handoff's band mean from above), and they are at fixed lengths,
  while the handoff's windows grow with the height, and the measured constant falls
  with the length. The remark now says what was measured, adds a table by length and
  band (`src/tree_band.py`, which reproduces the reviewer's values), and states the
  conclusion as a conditional one. (2) The summary of Corollary 52 omitted "`a` not on
  a cycle"; for the root 1 the constant is `1/(2 ln(4/3))`. The others: the sentences
  under the first table did not match it (`0.59` for `0.48`); the table of the mean
  three-count had no sampling error, and the run shown is 1.3 standard deviations high
  (I repeated it with twelve seeds); "at least `0.64 rho(R)`" holds at the mean count
  only; `P(7)` is invariant only above its root, so Corollary 50 (b) needs an additional
  term for it; "contributes exactly when" and "contributes nothing" hold up to the error
  of (b) only (counterexample `L = 64`, `x = 10367` for the root 7, which I checked); the
  meaning of `C_T` for an infinite budget; Pratiher's bound for the point mass at `-1`
  is `(4/3) 2^{-k}`, not `(3/4) 2^{-k}`; the recursion (7) of that paper is the one-step
  form of Proposition 51 (a) and is now cited; the formula in Wirsching's notation was
  off by the factor `2^{-(n+1)}`; `0.193` for `0.192`; one clause in the proof of
  Proposition 51. Tested by the reviewer with its own programs: every exact identity of
  Proposition 49 on 540 windows; the chain of its proof as an inequality on 8149 pairs
  of a window and a budget; the left side of Lemma 48 for real `u` and `Lambda` and 13
  roots; Corollary 50 (b) on 1948 windows for each of the roots 7 and 5; ten rows of the
  table of the two trees with its own multi-limb engine; Proposition 51 in exact
  arithmetic for `n <= 4` and 12 roots; all 33 entries of the table of point masses.
  Not checked by the reviewer: the results taken as given (T1 to T3, Lemma 21,
  Proposition 30, Corollary 31, Theorem 32, Lemma 45, Theorems 46 and 47); the
  inequalities with the unknown constants themselves; the rows of the two-trees table
  with `K >= 16384`; the band `[0.49, 0.51]` and the handoff's own lengths; whether the
  handoff's Steps 2 to 6 go through at infinite budgets; `src/check_handoff.py`.
* `src/check_handoff.py`, check N24: `W_1, ..., W_8` for the tree of 1 without sampling
  (the tree below a bound exactly, closed above by the point masses of Proposition 51,
  which gives a lower and an upper value `2 * 10^{-7}` apart) against the table; the
  rule `int Lambda (V f) = int Lambda f + delta int f` on a test function, and
  `int Lambda (D - V D) = 1 - delta^2/2` by quadrature. Changes that it detects: the
  weights `2^{-k}` for `3 * 2^{-k}`; returns through 1 counted; predecessors for every `k`;
  the old value of `W_8`; an entry off by `2 * 10^{-6}`; the first moment moved by
  `theta - 1`; `D` without the empty blocks; `1 - delta^2`; a shifted `V`.
* `src/check_handoff.py`, check N21, for the section "The levels of a tree": the levels
  built from the root by predecessors against the levels found by iterating forward
  (roots 1, 5, 7, all odd `N < 2^15`, five levels), and five reciprocal sums from the
  predecessor tree against the forward values of `src/levels.c`; the bounds on the number
  of odd integers of a block and the integral of `1/n` against `2/(N ln 2)`, exactly piece
  by piece (the error times `N^2` is at most 1.9, the proof uses 32); the block of the
  family that contains a given `N`; the transform of one step and the Fourier coefficient
  `1/(ln 2 + 2 pi i k)`; the local limit theorem in the form used (the largest error is
  `0.137/sqrt(k)`); the constant `1/delta` and the `L^1` convergence on the exact model
  `g_j = V^j 1[0,1)`; the two bounds for periodic functions; and the left side of Lemma 45
  from the definitions, at `Lambda = 8, 12, 16`, against the values of the C program.
  Changes that it detects: predecessors without the condition `N != a`; `(2^k M + 1)/3`;
  `1/(N ln 2)` for `2/(N ln 2)`; `frac(u - xi)` for `frac(xi - u)`; `xi` with `j theta`
  subtracted; `e^{-sigma theta}` in the transform; the conjugate Fourier coefficient; the
  variance 1 for 2; `1/theta` for `1/delta`; the relation of Lemma 45 with the level not
  lowered (13.5 times the true value at `Lambda = 16`), with the shift `1.5` for `log2 3`
  (4.1 times), with the weights `2 * 3^{-k}` (2.5 times). The constants 32, 2 and `8/T^2`
  of the proofs are not sharp, and the check does not see changes within their slack.
* `src/levels.c`, `src/levels_report.py`: the tables of that section. The level sums use
  every odd `N < 2^30` and a sample of `4 * 10^8` starts up to `2^126` (192-bit
  arithmetic; an orbit that would leave it is counted as lost, and none was). The
  measured limits for the roots 5 and 7 agree with `(1/2) ln(4/3)` times the densities
  found independently by `bin/inv_density` to `10^{-4}` and `3 * 10^{-4}` of the density.
* `src/check_handoff.py`, check N22, for the section "The three counts of the handoff
  inside one window": the exact part of Proposition 49 on 300 small windows of arbitrary
  length (the count in `2D` by parity, the count in `3D` by the power of two, the bound on
  `n_k`, the number of `k`, the algebra); the rounding term of Proposition 49 without the
  position of the window, on 160 further windows, half of them with `x` up to `2^60`
  (`|n_k - 3L/2^k| < 1`, at most one multiple of `2^{k_0}` in `3D`, the difference below
  `k_0 + 1`; its largest value is `0.28` of `log2 L + 4`); the counts used in the proof of
  Lemma 48; the
  middle step `C_S(3D) = 3 O_{S+1}` on 24 real windows of length 256 and 300 at 24 to 34
  binary digits (largest error `0.08 L`); the left side of Lemma 48 on windows that do not
  start at a power of two; Corollary 50 (b) for the orbits through 7 and through 5.
  Changes that it detects: the odd members taken as `2n + 3`; `J_k` with `k` for `k - 1`;
  `|n_k - 3L/2^k| <= 0.4`; the number of `k` bounded by `log2(x + L) + 2`; `k_0` lowered by
  2; `|n_k - 3L/2^k| < 0.6`; the rounding term bounded by `k_0 - 2`; the middle step
  with `O_S`, with `O_{S+2}`, with the even members, with the factor 2.5; Lemma 48 with the
  level not lowered or with `2 * 2^{-k} I`; Corollary 50 with the factor 1 or 3 for 2, or
  with the even and odd members exchanged.
* `src/three_counts.py`, `src/three_mean.c`, `src/tree_gap.c`, `src/tree_gap_big.py`,
  `src/tree_band.py` and `bin/win` with a root: the tables of that section. `bin/tree_gap` (128-bit arithmetic,
  its own fate table) and `bin/win` (the big-integer engine, with a label added for the
  orbits through the root) agree at 40 binary digits (`0.0454, 0.0448, 0.0398` against
  `0.0462, 0.0443, 0.0394` for the two means and the error, from different random
  windows). The label is also tested end to end: `src/check_win.py` regenerates the
  window positions and compares every key of `bin/win` with a direct big-integer
  computation, for the roots 7, 5 and 27 at 40 to 2000 binary digits.
* `src/check_handoff.py`, check N23, for Proposition 51: the law of `Syrac(Z/3^n Z)` for
  `n <= 4` in exact rational arithmetic (it sums to 1 and gives no mass to the multiples
  of 3); its point masses at 5, 7, 11, 13, 17, 27 against the sums of `3^n 2^{-v}` over the
  levels built by predecessors, and at 1 against the sum over the levels up to `n` with
  the weights `(3/4)^{n-j}`; the identity `3^n 2^{-v} = (a/N) 2^{-s}` and the definition of
  a level, member by member. Changes that it detects: the weights `(1/2)^{n-j}`; level 0
  left out; `log2(1 + 1/N)` in `s`; the series over the valuations not summed over its
  period; earlier visits of the root counted; predecessors for every `k`; the point mass
  taken at `a + 3`; the inequality reversed. `src/syracuse_atoms.py`: the table up to
  `n = 11`, in floating point.
* `src/levels.c` (mode `profile`), `src/levels_profile.py`: the table of `g_j` sampled
  directly. A first version mishandled the blocks between `2^51` and `2^52` (a shift by a
  negative count), which removed 2% of the mass of the levels near 100; found because
  the integrals of `g_j` fell below `(2/ln 2) W_j`, and corrected. After the correction
  the integrals, the means, the variances and the `L^1` distances agree with the
  reviewer's independent sample to the sampling error.
* `src/check_handoff.py`, check N25, for the section "Visits to an octave": the T-orbit
  between two odd points, the residues modulo `3^{k_0}` of its points from the last `k_0`
  valuations, and their sizes, on 60 random starts; `g_y(N) = g_y(Syr(N))` when both are
  at least `2y`, for all odd `N < 3000` (and 35 cases with `Syr(N) < 2y` where it fails
  for the even points, so the second condition of Lemma 53 is needed); the residue
  classes of the tuples of valuations in `[0, H)`; the count of the first `n_0` steps
  against the model, tuple by tuple (126 tuples, six classes modulo 9; the largest
  difference is 0.05 of the bound of Step 5, and the totals agree to four digits); the
  bounds of Step 4; `sum_t w(x + t) = 1`; the sum `sum_{j <= 5c} E w(c - S_j)` computed
  from the exact `p_j` (`2.2593, 2.3779, 2.4077, 2.4094` at `c = 20, 40, 80, 160`); the
  sum of the normal densities; the law of `Syrac(Z/3^k Z)` for `k <= 3` in exact
  arithmetic, the values modulo 9 and the sum over the even points `2 rho(r)`; the
  arithmetic of Lemma 53; the tail of the sum of the valuations; `p_1 = 0.286` and the
  tail of the number of visits on the walk; the harmonic mass of an octave; and 3000 real
  orbits. Changes that it detects: `F` with the partial sums from the wrong end; one more
  even point per step; the invariance without the condition on `Syr(N)`; the bound of
  Step 5 with `0.02` for `12`; the factor `3/2` for 2; the constant `1.2` for `2.85`;
  `2^{-h/5}` for `2^{-h/12}`; a drift changed by `0.05`; the odd points with `N >= y` only;
  classes modulo `2^{|a|}`.
* `src/octave.py`: the measured table of that section (real orbits followed to 1).
* `src/check_handoff.py`, check N26, for the section "The upper half of the octave law
  and the unbounded orbits": `E 2^{theta - a} = 1` in exact arithmetic, and on 40000
  simulated walks the maximal inequality `P(sup > x) <= 2^{-x}` (measured `0.77` to `0.86`
  times `2^{-x}` for `x = 1, ..., 8`) and the bound for the end of the walk below
  `B_0 - J`; `Syr^j(x) + 1 <= (3/2)^j (x + 1)` and the height `L_1`; on real orbits, for all
  odd `N < 9000` with `y = 3000` and `z = 200`: the set `U(y)` is carried along below `y`
  (999 cases; above the threshold it fails in 292 cases), the set `A(z, y)` above `z`
  (4400 cases; below `z` it fails), a member of `A(z, y)` below `y` is in `U(y)`, and the
  first point `>= y` after a point below `y` is below `2y`; the count of the odd integers
  of `[0, X)` and the factor `1/3` of Lemma 56, also on a test set (the orbits through 5);
  `P(H > 1) = 0.50`, `E H = 1.44` and `pi([0, 1]) = 0.50`, so that `C_3` is about 6; the two
  inequalities for the cut-off counts; the mean, the variance and the two Chebyshev
  bounds for the sum of the valuations, from the exact `p_n`; the whole renewal sum
  `ren(x)` from the exact `p_j`: `1.3999, 2.4091, 2.4094, 2.4094, 2.4094` at
  `x = 0, 5, 20, 80, 160`, and bounded for all `x`; on 1500 real orbits at `y = 2^22` the
  three parts of the orbit and what a late visit requires (223 late visits); returns on
  6000 real orbits against `2^{-beta}`. Changes that it detects: the maximal inequality
  with `2^{-1.6 x}`; the end of the walk with `0.05 C_0`; the growth with one factor `3/2`
  less; `L_1` with `+1` for `-3`; the threshold of `U(y)` at `3y`; `A(z, y)` without the
  condition `N >= z`; `1.2 y` for `2y`; `2/5` for `1/3`; the cut-off inequality without the
  term `1[c* >= M]`; Chebyshev with `0.02` for 2; `2/delta` for `1/delta`; the late visit
  with `8z` for `z`; the returns with the lower bound `0.9 * 2^{-beta}`.
* `src/returns.py`: the measured returns and climbs of that section.
* N27 (in `src/check_handoff.py`), the finite steps of Proposition 60, Lemma 61 and
  Theorem 62: that `T(N + c) = T(N) + 3c/2` for odd `N` and even `c`, and that the number
  of the odd `N` of a block that have not met `N + c` is the count over the residues
  (blocks of `2^10` integers, all even `c < 16`); Proposition 60 as a statement on
  integers for the orbits through 5, 7 and 17 on 72 blocks and functions `psi` (the two
  sides are in a ratio of at most 0.10), with every pair that has met having the same
  membership, and 111 pairs in a block at 0 that have met within 400 ticks and differ
  (18 that have met within `beta = 10` ticks), where the hypothesis `X >= 2^beta N_0`
  fails; that the first `n_0` valuations with a sum below
  `sigma` are a function of `N` modulo `2^sigma` and each tuple takes `2^{sigma-|a|-1}` odd
  residues; `c(N) = c(a; N)` against the orbit, also with `y` on the orbit, the jump
  points, `Theta_k` and its bound, in exact arithmetic; that a pair with a jump point in
  `[eta H, H)` has its walk value in `[lambda - l - 1, lambda + 1]` (9082 pairs); the mean
  number of visits of the walk to a unit interval, `4.7 to 4.9`, against `2/p_1 = 6.99`; the tail
  of the sum of the valuations exactly, for `n <= 120`; summation by parts; and on 30000
  real orbits at `y = 2^22` the covariance of the tree of 7 and the cut-off count (within
  one standard error of 0). Changes that it detects: the block at 0; `c` for `3c/2`; the
  mean of `psi` over all residues; `2^{sigma-|a|}` for the count of residues; the count
  without the offset `F_k`; `Theta_k <= 2^{s_{k-1}}/6`; the window without its lowest unit;
  `0.5^n` for the tail; `1/p_1` for `2/p_1`; a set made from the count in the place of the
  tree.
  N27 does not test the assembly of Lemma 61 or the steps of Theorem 62 beyond a
  covariance, and it takes `p_1 = 0.286` as a constant; the eleventh review tested the
  assembly with a program of its own.
* `src/octave_share.py`: the table of the remark "Measured" of that section.
* N28 and N29 (in `src/check_handoff.py`) test the proof of (PE) and of its rate in
  `notes/pair-chain.md`; they are described there.
* An eleventh review (an independent reader) of the section "The share of an invariant
  set in an octave": no error. It re-derived Proposition 60, Lemma 61 (every step and
  every factor of 2 of the final display), Theorem 62 and Corollary 63, and tested them
  with programs of its own: Proposition 60 on 650 blocks of real orbits with the left side
  maximised over all `psi` (largest ratio of the two sides 0.096) and on the basins of the
  three cycles of `3n - 1`; the whole assembly of Lemma 61 in exact arithmetic on 13
  parameter sets; `p_1 = 0.2868`; the measured table from its own sample and by running
  `src/octave_share.py` unchanged (digit for digit). It found a set that satisfies only the
  weaker hypothesis of Lemma 53 and for which step (i) of Proposition 60 fails, so the
  stronger hypothesis is needed. One gap (the remarks and summaries said more than
  Theorem 62 stated; repaired by its (d) and (e), which the reviewer derived) and eleven
  points of wording, all applied: the hypothesis named in the summaries, the
  over-strong summaries, the stale citation "Theorem 61" in `src/octave_share.py`, the
  opening status, the case `sigma = 1`, `X` need not be a multiple of `2^beta`, the
  cross-references in the proof of Theorem 62, `x_{j_1+1} = H` in (5) of Lemma 61, the
  effective threshold, the N27 entry, and stale sentences of the report.
* A twelfth review, of Theorem 62 (d), (e) in the form written here and of the rate in
  `notes/pair-chain.md`: (d) and (e) follow from the proof as written; one wording point
  (what `m~_M` is) applied. The findings on the rate are listed in that note.
* Not reviewed by anyone but me: N29 (the reviewer read it but did not use it), the comparison of the residue-class statements with the
  literature in the remarks after Corollary 39 (the reviewers could not read that
  preprint), the checks N20 to N26, the measured profile and the first-moment remark
  added to "The levels of a tree" after its review, what was changed in the three
  sections of the eighth and ninth reviews after them (the new proof of the rounding
  term in Proposition 49, which is the reviewer's; the rewritten remark "Two trees
  inside the same map" with its conditional statement, the table by length and band and
  `src/tree_band.py`; the larger sample of the octave table), and what was changed in the
  section "The upper half of the octave law and the unbounded orbits" after its review
  (the corrections listed in the next point).
* A tenth review (an independent reader) of the section "The upper half of the octave law
  and the unbounded orbits": no error and no gap. It checked how the earlier results are
  used and quoted (the relation of Corollary 31 for a set that is invariant only below a
  threshold, the facts (F1) to (F3), the chain Lemma 56, Lemma 53, Lemma 57 with its
  parameters, the order of the limits), and tested with programs of its own: the growth
  bounds in exact arithmetic (240000 cases), the sets `U(y)` and `A(z, y)` being carried
  along (each fails without its hypothesis), the walk and its maximal inequality, the
  renewal sum, the two cut-off inequalities as statements on integers (42400 cases; the
  lower one fails without the term `1[c* >= M]`), the three parts of the orbit on 343600
  real orbits up to `lambda = 6400`, Lemma 57 on the real set `U(2^28)` (all odd `N < 2^28`),
  and the returns and climbs with another seed (its program and `src/returns.py` differ by
  at most 2.1 standard errors). Nine points of wording, all applied: the false sentence in
  Step 4 ("the points before `Syr(N)` are at least `Syr(N)`"), "hence" for "that is" in
  Lemma 57, the case `M = 1` and "Steps 3 and 5 to 7" in Theorem 58 (b), the over-compressed
  summary, "implies" for "says", "up to `eps_1(M)`", three wrong digits of `ren(x)` (the
  check summed too few terms; it now sums 1500 more), the starts of the measured remark,
  and letters used twice. It did not check Tao's theorems, Lemma 21, Proposition 30,
  Corollary 31, Theorem 32, Lemma 53, Theorem 54 and Corollary 55 themselves, could not
  open Feller's book or search the literature on `d(D)`, and notes that nothing about `D`
  itself can be seen numerically, since no unbounded orbit is known.
