# Collatz lab

Working material for the handoff *Collatz research handoff — Counting by odd steps with
unrestricted trajectory height*. The task taken up here is its "first priority": the band
average `E_i` of Section 4.

**Read `notes/findings.md` first, then `notes/window-mixing.md`, `notes/first-passage.md`
and `notes/literature-2026.md`.** In short:

* **Where it stands (December 2026).**
  * The handoff's six steps. Step 1 (the pair estimate) is proved, with its rate
    (`notes/pair-chain.md`, Theorem 3). Step 6 is Mazur's predecessor theorem (two 2026
    preprints, not refereed). Every step of its qualitative statement has been checked here
    from Tao's published Proposition 1.14 (`notes/literature-2026.md`,
    `src/check_mazur_section3.py`) and re-derived by an independent review: no fatal error,
    one gap with its repair. Its Lean code was not compiled here. The band average `E_i` of
    Section 4, on which Steps 2 to 5 rest, is equivalent to the conclusion it is meant to
    give.
  * What is left. Given Mazur's theorems the conjecture is equivalent to density one for the
    tree of 1, which is the conjunction of two parts.
    (1) No unbounded orbit. With Mazur's theorem and Corollary 59 of
    `notes/window-mixing.md` this is equivalent to the octave law, and with Corollary 66
    there to the share `d(P(a))` of all orbits that pass through `a` tending to 0 as
    `a -> infinity` (the upper bounds for single trees are in the list below). It is expected
    for every map `n -> (3n + k)/2`.
    (2) No second cycle. This is a Diophantine statement that depends on `k`: `3x + 1` on the
    positive rationals with denominator `k` has several basins of positive density for 13 of
    the 21 odd `k <= 61` prime to 3, and every argument here treats these maps alike
    (`notes/findings.md`, section 4.3).
  * What a counterexample would look like (Corollaries 7 and 8 of `notes/pair-chain.md`):
    runs of about `sqrt(log x/log log x)` consecutive non-reachers starting at a positive
    proportion of the integers, and both kinds of start in every window of relative length
    `(log x)^{-0.0375}`.
  * The second handoff, on frozen blocks and budgets (`notes/plateau.md`, checked by me only).
    Its examples are correct. Its parity-word count is a weaker form of Theorem 22 of
    `notes/window-mixing.md`, and it stops at the same wall: every bound here is on a share of
    starts, and a share bound says nothing when one start is missing. With one missing start
    the question is the least counterexample, that is, the conjecture. A backward sieve found
    there (the least counterexample is the least member of its own tree) excludes, for
    example, `n = 4 mod 9`. Its Section 6 lemma on orbits without a repeated value is correct
    and elementary.
  * The constant of Step 6 (`notes/predecessor-constant.md`, reviewed independently). It can
    be made explicit, with `log(1/c_a) = O(a^{1/A})` for every `A`. It would be polynomial in
    `a` if the limit density of Tao's Syracuse random variable were in some `L^p`, `p > 1`.
    That density is positive on the 3-adic units and not square integrable.
* The handoff's finite identities check out.
* The missing estimate `E_i <= M / (sqrt(i) (ln i)^2)` is not proved, and the measurements say
  it is not a missing logarithm. On exact data up to 65536-bit starts the band average is a
  constant times the probability that the odd-step count equals the budget. It is small only
  where almost every start of the level has already been found, which is what the argument is
  supposed to deliver.
* In the mirror map `3n - 1`, where three basins coexist, the same average with true fates
  stays at `0.23 / sqrt(i)`. Nothing in the present method distinguishes the two maps.
* New exact statements: a random-walk floor showing that the `1/sqrt(ln N)` order of the pair
  estimate cannot be improved by synchronous meeting; transport identities for neighbour
  differences; a mean-value relation for the shell density of any tree.
* A proved replacement for the missing step, in descent form (`notes/first-passage.md`): the
  first-passage value of a uniform start has density at most a power of `log n` with respect
  to the uniform law at the landing level. Iterating the classical parity-vector argument
  through this bound gives: all but a vanishing proportion of `n` (natural density, with a
  rate) have an iterate below `(log n)^p` for every `p > 9.9911...`. The proof is elementary,
  machine-checked in its finite parts and independently re-checked.
* The same count works for any window `[X, X + H)`, however large `X` is: almost all of its
  members come down by the factor `H`, to `(X/H)(log H)^p`, and on the way the whole window
  funnels through polylogarithmically many integers (Corollary 13). The bound beats plain
  parity counting for windows of about `2^650` integers and more; on exact data the effect is already there
  at sizes where the theorem says nothing (`2^20` consecutive 200-bit starts land on about
  6600 integers, half of them on 630). For the
  handoff this says that the odd-step counts of a window of length `L` at height `x` are
  governed by a few thousand values at height `x/L`.
* A sufficient condition for lowering the exponent `9.99` is identified (Proposition 16,
  Corollary 17 of `notes/first-passage.md`): a bound for the probability that two members of
  a window reach the floor of the window after the same number of ticks and odd steps. If
  that probability is at most `C/k^alpha` for windows of length `2^k`, the exponent becomes
  `(1/2 - alpha)/0.05`, and for `alpha = 1/2` the height `(log n)^{9.99}` becomes
  `(log log n)^{9.99}`. The hypothesis is not proved. For random windows up to `2^30` the
  probability is about `0.12/sqrt(k)`; for windows that end at a power of two it stays near
  0.1 with no decay up to `2^16`, so a bound uniform over all windows is not supported by
  the data at these sizes (the corollary needs only a mean over sub-windows). It is the
  handoff's kind of statement (pairs, synchronous meeting) with the inequality reversed.
* With the mixing estimate of Tao's paper as an input (`notes/window-mixing.md`; three
  statements are quoted from the paper, among them its main estimate, the rest is proved
  there and reviewed part by part):
  * in every window `[X, X + H)` all but a proportion `C_A (log Z)^{-A}` of the members have
    an iterate below `(X/H) Z`, for any `Z` (Theorem 22);
  * the number of odd steps that a window of `2^h` odd integers needs to come down is
    asymptotically normal, mean `2.409 h`, standard deviation `5.289 sqrt(h)`
    (Corollary 26);
  * every union of trees has a natural density (Theorem 32; the existence is known, the
    proof and the error term are different), and its shares in the residue classes modulo
    `3^k` are equal up to `(log x)^{-A}` for every `A` (Theorem 38; equal shares are known
    for all moduli with the rate `(log x)^{-1/2}`, and a better rate is an open problem of
    the Petojević and Tamura preprint);
  * a rate for that density: the proportion of the odd integers up to `x` in a union of
    trees is within `C (log x)^{-1/28.6}` of its density, uniformly in the set
    (Theorem 41, using an estimate of Rhin for `|u log 2 + v log 3|`). Two sharper forms
    (Theorems 43 and 44, written last and reviewed separately): the exponent `0.0375`,
    and, for the proportion averaged over one binary digit of the scale, the rate
    `(log x)^{-1/2}` with no estimate of how well `log2 3` is approximated by fractions
    (`(log x)^{-m/2}` for `m` such averages);
  * the handoff's hit counts on a dyadic block: the proportion that reaches 1 within
    `h/delta + w sqrt(2h/delta^3)` odd steps tends to `d_1 Phi(w)`, with `d_1` the natural
    density of the tree of 1 (Corollary 34). The shape of the count is settled; the number
    `d_1` is not bounded from below by anything here.
  * the levels of a tree, for every root `a` (Theorems 46 and 47; reviewed independently,
    no error found in a proof): the sum of `1/N` over the starts that reach `a` in exactly `j` odd steps
    tends to `(1/2) ln(4/3) = 0.1438` times the density of the tree; and the proportion of
    a block `[2^L, 2^(L+1))` with exactly `j` steps is a normal density in `L` times a
    fixed function of the fractional part of `L + j log2 3`, in the mean over `L`. For two
    disjoint trees the two limits add up to at most `0.1438`. Measured for the roots 1, 5
    and 7: the mean of the level sums of the tree of 1 over `j` from 130 to 150 is
    `0.14384`, and the count with exactly `R` steps moves by a quarter to a third from
    one `R` to the next. The local limit theorem converges slowly: at the levels 100 to
    140 its error is still a seventh of the mass, mostly because the level `j` is centred
    at `j delta + 3.6` and not at `j delta`;
  * the three counts of the handoff inside one window (Lemma 48, Proposition 49,
    Corollary 50; independently reviewed, the error term repaired): for every window `D`, the hits of
    `3D` at budget `S` are three times the hits among the odd members of `2D` at budget
    `S + 1`, up to an error that is small for every single window. So the handoff's
    `C_R(D) + C_R(2D) - C_S(3D)` is `2 (Ev_R - O_R) - 3 (O_{S+1} - O_R)`, a comparison of
    the even with the odd members of `2D`. For a set and its complement with true fates
    the two shortfalls add up to `2 |Ev - O|`, up to that error. Measured for two real
    trees of the map `3n + 1` (the orbits through 7, measured density 0.19, and the rest):
    at windows of a fixed length the mean shortfall of each of the two is of order
    `1/sqrt(K)` at `K` binary digits (`0.56/sqrt(K)` at the length 64, up to `K = 65536`),
    with a constant that falls with the length; inside a band it shows no decay with `K`
    at a fixed length. The window lengths that the handoff uses at large heights were not
    reached, so this does not show that the handoff's inequality fails for the tree of
    7 (an earlier version of this file said that it does; the review corrected that).
    What holds is conditional: if the handoff's Steps 2 to 5 are valid, the inequality
    cannot hold both for a set of density strictly between 0 and 1 and for its
    complement.
  * the point masses of Tao's Syracuse random variables are sums over the levels of a
    tree (Proposition 51), so a lower bound `c 3^{-n}` for the point mass at `a` for
    infinitely many `n` gives the density `2c/(a ln(4/3))` for the orbits through `a`,
    for `a` not on a cycle, and `c/(2 ln(4/3))` for `a = 1` (Corollary 52; independently
    reviewed). No such lower bound is proved.
  * visits to an octave (Lemma 53, Theorem 54, Corollary 55; independently reviewed, no
    error or gap found): the mean number of points of an orbit in `[y, 2y)` and in a class `r` modulo
    `3^k` exists, and its lower limit as `y -> infinity` is at least
    `(ln 2 / ln(4/3)) P(Syrac(Z/3^k) = r)` for the odd points and twice that for all
    points. This is the lower half of the "octave law" that Pratiher (arXiv:1608.03600v8)
    states as a conjecture; summed over the classes, the trees rooted at the odd numbers
    of an octave have densities that add up to at least `2.409 - o(1)`. The upper half is
    a statement about returns to an octave from far below and is not proved. Measured on
    `2 * 10^6` orbits per octave: `2.409` and `2.410` odd points at `2^30` and `2^45`, against
    `2.409`; at `2^20` the count is lower by 0.65%.
  * the upper half of the octave law and the unbounded orbits (Lemmas 56 and 57,
    Theorem 58, Corollary 59; reviewed independently: no error and no gap, nine points of
    wording applied). Let `D` be the set of the unbounded orbits; it has a density `d(D)`,
    and it is not known whether `d(D) = 0`. For the count of all points in the octave cut
    off at a fixed `M`, the mean is in the limit between `2/delta + d(D) - eps(M)` and
    `2/delta + M d(D)`, where `eps(M)` tends to 0 as `M` grows. So the means of the cut-off
    counts agree with the octave law, up to such an error, exactly when almost no orbit is unbounded, and
    Pratiher's conjecture implies that almost no orbit is unbounded. Two statements
    about bounded orbits come out of the proof: the bounded orbits that return to an
    octave `[y, 2y)` from below `y 2^{-sqrt(log2 y)/2}` have a density that tends to 0, and
    almost every `N` has an unbounded orbit or an orbit that stays below
    `N 2^{2 (log2 N)^{1/8} + 1}`. If predecessor sets have positive density (Mazur's preprint,
    not refereed; every step checked here and in an independent review, with the earlier
    paper of his on which it rests, down to Tao's published Proposition 1.14), `d(D) = 0` means that no orbit
    is unbounded at all. None of this shows that any orbit is bounded, and none of it
    distinguishes the tree of 1.
  * how the points in an octave are divided between invariant sets (Proposition 60,
    Lemma 61, Theorem 62, Corollary 63; eleventh review: no error, one gap between the
    results and their summaries, repaired). It uses the pair estimate (two starts at a
    small distance have orbits that meet, for most starts), which is proved in
    `notes/pair-chain.md`. For every set `G` of odd integers such that every odd
    `N >= N_0` is in `G` exactly when `Syr(N)` is, the mean of `1_G(N) min(g_y(N), M)` is in
    the limit between `d(G) (2 rho(r)/delta - eps(M))` and `d(G) 2 rho(r)/delta + M d(G cap D)`,
    and if `d(G cap D) = 0` it is `d(G)` times a number that does not depend on `G`, up to
    `o(1)`. So on every set of bounded orbits the octave law for cut-off counts holds with
    the factor `d(G)`; in each residue class the mean count per member is, in the limit,
    the same for all such sets of positive density; and the excess over the octave law
    is carried by the unbounded orbits alone. The part that does not need the pair
    estimate is an exact inequality (Proposition 60): on a block, an invariant set is
    independent of the first `sigma` parities of the orbit, up to the proportion of the
    pairs at distance below `2^sigma` that have not met. The proof says nothing at
    reachable heights (it needs `log2 y` above about 9000 for its parameters to exist,
    and far more for its bound to be below 1). Measured there anyway, on `10^6` orbits
    per octave: the tree of 5, 7, 17 or 85 and the cut-off count are uncorrelated to
    within 2.1 standard errors, at a resolution of `0.001`. In the limit, then, no count
    of visits to an octave in residue classes modulo a power of 3 can tell the tree of 1
    from another tree of positive density.
  * an upper bound for a single tree (Theorem 64, Corollaries 65 to 67; the first three
    reviewed independently: no error and no gap). Asymptotically Theorem 58 gives
    `limsup d(P(a)) <= d(D)`, which is void if `d(D) > 0`. For every single `a`:
    `d(P(a)) <= C_A (log(m(a) + 1))^{-A}`, where `m(a)` is the least number whose orbit
    contains `a`, from a bound on the first point of an orbit below a level `z` (it falls in
    any set of at most `z 2^{-11 sqrt(log2 z)}` numbers with density at most
    `C_A (log z)^{-A}`). The points with `d(P(a)) >= c` lie on the orbits of finitely many
    numbers; given Mazur, `d(P(a))` is small exactly when `m(a)` is large. From below, the
    trees are not flat at the scale of a point: `y sum d(P(a))^2` over an octave tends to
    infinity (Corollary 67, from the lower half of the octave law, Theorem 54, and the fact
    that the limit density of Tao's random variable is not square integrable; reviewed
    independently: no error).
    Measured at `2^20`, `2^24` and `2^28` (`src/tree_mass.c`, `src/least_ancestor.c`,
    `src/least_ancestor.py`): the largest `d(P(a))` of an octave `[y, 2y)` is between
    `2.2 y^{-1/2}` and `2.7 y^{-1/2}`, on the orbits of path records, as the random-walk model of Lagarias and
    Weiss predicts; the law of `m(a) d(P(a))` given `a/m(a)` does not depend on the height,
    and in the mean over each class it is the octave law.
  * where two independent orbits meet (Lemma 68 and Corollary 69; reviewed: no error). The
    orbits of two random starts meet at `a`, not on a cycle, with the pair density
    `d(P(a))^2 - sum_{Syr(p) = a} d(P(p))^2`. The proof uses `d(P(a)) = sum_p d(P(p))`, which
    Theorem 64 supplies. Given Mazur's theorem, the conjecture is equivalent to "two random
    orbits meet with pair density 1". Up to the verification bound, the pairs of the tree of 1
    that meet at height `z` or above have the pair density
    `sum_{p >= z > Syr(p)} d(P(p))^2 - sum_{1 < a < z <= Syr(a)} d(P(a))^2`, the net flux of
    squared tree densities down across `z`. Measured (`src/meet_pairs.c`, `src/pred_split.c`,
    `src/first_passage_pairs.c`):
    * 45% of the pairs meet at 5, 12% at 1 and 10% at 11 (`6.45 * 10^8` pairs);
    * the probability of meeting at height `z` or above is about `11/z` from `2^17` to `2^26`
      (same pairs); a heuristic with the octave law's residue classes modulo `3^k` predicts
      11.2 to 11.5 (`src/constant_heuristic.py`);
    * the probability of the same first passage below `z` is about `6/z` from `2^6` to `2^22`
      (`2 * 10^8` pairs); `notes/first-passage.md` names a bound of this kind, uniform in the
      height of the starts, as an input that would give a power rate;
    * at the measured heights, most of the mean number of common points in an octave,
      `y sum d(P(a))^2`, comes from pairs that meet below the octave and whose common orbit
      then climbs into it (`4 * 10^7` pairs).

    `P(c >= z) -> 0` for all pairs would be the conjecture, given Mazur; Theorem 64 gives
    neither that nor the measured `O(1/z)`.
  * how fast Tao's mixing is (`src/chi_pow2.py`, `src/syrac_fourier.py`). A dynamic program
    over the level and the sum of the valuations computes a Fourier coefficient of
    `Syrac(Z/3^n)` in `O(n^2)` operations, exactly up to a cut of probability below `10^{-68}`.
    * The largest coefficient sits at the frequencies `+-2^j` with `2^j` about `3^n/90`, within a
      factor 2.5. That is
      checked over all frequencies up to `n = 17`, and over several families of frequencies
      beyond.
    * It decays exponentially: 0.0014 at `n = 40`, `1.6 * 10^{-5}` at 100, `4.0 * 10^{-28}` at 1000.
    * The rate per step falls to 0.056; a fit gives 0.0554. That is close to
      `I(log2 3) = 0.05498`, the large-deviation rate of the event that an orbit grows over `n`
      steps. The data alone do not single out `I`; a heuristic built on an exact identity from
      an independent review points to it.
    * Conjecture: the maximum is `e^{-(0.05498 + o(1)) n}`. Tao proves decay faster than every
      power, and I found no proof of exponential decay.

    Up to about `n = 20` the decay looks like `n^{-2}`, which is what an earlier Monte Carlo
    version of this remark reported. The independent review of that version found three
    over-claims, all corrected. The exact computation was added after that review and has had a
    review of its own: no error, eleven minor points, all applied. None of this makes the error terms here effective: the proofs use Tao's
    bound at `n` about `(log x)^{1/8}`, which is at most 3 at every computable height.
  * The raw proportion converges slowly. Below `2^28` the proportion of the integers whose
    orbit passes through 5 is 0.938 with a ripple of `1.3 * 10^{-4}` that falls by 3% between
    `2^20` and `2^27`; the frequencies and decay rates of its three strongest components are
    those of the roots of `e^{s log2 3} = 2 e^s - 1`, to three digits. The weighted average
    of Theorem 32 removes these oscillations: it stays between 0.93772 and 0.93778
    (`bin/inv_density`).
* **The pair estimate of the handoff's Step 1 is proved** (`notes/pair-chain.md`): for a
  shift `c`, the proportion `f_t(c)` of the starts `n` for which `n` and `n + c` have not
  met within `t` ticks is at most `C sqrt( (1 + log2(2 + |c|))/t )` (Theorem 3), and the
  handoff's form of it on progressions of odd difference follows (Corollary 5). The
  statement and the mechanism of the proof are those of a preprint of November 2026
  (Petojević and Tamura, Theorem 13.19); the proof is written out in the coordinates of
  that note and checked step by step (N28, N29). The part without a rate (Theorem 2) has
  had an independent review: no error, one case missing in an older lemma, now added. The
  rate (Lemmas 8 and 9, Theorem 3) and Corollaries 4 to 6 have had a second review: no
  error in the proofs; the last sentence of Corollary 6 (d) was vacuous as stated and is
  corrected, and several remarks were narrowed. `C` is not computed. Corollaries 7 and 8
  have had a third review: no error in the proofs; one step in the proof of Corollary 8 (c)
  written out, and several remarks narrowed.
* **What it gives for two trees** (`notes/pair-chain.md`, Corollaries 4 and 6, reviewed
  with the rate; Corollaries 7 and 8, reviewed separately). Any two sets closed under the map, such as the tree of 1 and a second tree,
  are almost never both present in a window of `W` consecutive integers at the height
  `x` when `W sqrt(log W) << sqrt(log x)`; a closed set of positive density contains runs
  of that length; and if every run of a bounded number of consecutive integers (or one
  growing more slowly than `sqrt(log x/log log x)`) contains a start that reaches 1, then
  almost every integer reaches 1. With Mazur's theorem that predecessor sets have
  positive lower density (read here; its elementary part checked, its analytic input
  from an earlier paper of his, read, not every estimate checked), the conjecture would follow from such bounded
  gaps. The handoff's Section 3 has a predecessor of `f` in every interval `[A, 4A/3)` with
  `A >= 64 f` (for the target 1 this is trivial). With Mazur's positive density of the tree of 1 and the rate of
  Theorem 43 of `notes/window-mixing.md`, every interval `[X, X + X (log X)^{-0.0375})`
  contains one for large `X`, and if some integer does not reach 1, also one that does not
  (`notes/pair-chain.md`, Corollary 8; for the tree of 1 this beats the trivial witness
  `2^j m`, `m < 2^71`, only for `log X > 2^1862`). Nothing here closes the distance between
  `x (log x)^{-0.0375}` and `sqrt(log x)`.
  These statements hold for every closed set, also for the map `3n - 1`, which has three
  known cycles, so they say how two trees would have to lie, not that there is only one.
  The same holds on the positive half-line: `3x + 1` on the positive rationals with
  denominator `k` is `n -> (3n + k)/2`, its offsets are `k` times those of `3n + 1`, and 13
  of the 21 odd `k <= 61` prime to 3 have two to nine basins of positive density
  (`notes/findings.md`, section 4.3; `src/basins_3npk.c`). What an argument insensitive to
  `k` can still aim at is the absence of unbounded orbits; the absence of a second cycle is
  a Diophantine statement that depends on `k`.
* **The descent theorem for full blocks is not new.** A search in December 2026 found it in a 2026 preprint with the
  same exponent, together with stronger claims (natural density for any threshold; positive
  lower density of the tree of 1; sharp coalescence of pairs). `notes/literature-2026.md`
  lists them (three were read since, the others are known from summaries only) and what
  they imply for the handoff: in particular that density one for the tree of 1 would be
  equivalent to the conjecture.
* For the tree of 1 the obstacle is at bounded heights, not in Section 4: every bound of this
  kind is void at the verified range `2^71`.

Nothing here proves or disproves the Collatz conjecture.

## Layout

| Path | Purpose |
|---|---|
| `notes/findings.md` | results, with each statement marked exact, measured or heuristic |
| `notes/window-mixing.md` | descent in every window, the normal law of the step count, densities of invariant sets, residue classes; from the 3-adic mixing of Tao's paper |
| `notes/first-passage.md` | pointwise landing bound and descent to polylogarithmic height, with proofs |
| `notes/plateau.md` | the plateau handoff (frozen blocks and budgets) compared with this repository; its examples and Section 6 rechecked; a backward sieve, and the visit exponent 0.9500 |
| `notes/pair-chain.md` | the pair estimate: its floor, a full proof (following Petojević and Tamura) with and without a rate, and what it gives for windows, runs and two trees |
| `notes/literature-2026.md` | the 2026 preprints: what was read, what is known from summaries only, and what follows |
| `results/*.tsv` | tables produced by `src/summarize.py` |
| `src/check_handoff.py` | brute-force checks of the handoff's finite claims and of the new identities |
| `src/core.h`, `src/pair.c` | 64-bit starts: neighbour statistics for `3n+1` and `3n-1` |
| `src/big.h`, `src/win.c` | exact window engine, any height, lineage merging |
| `src/check_win.py` | the engine against a direct Python computation |
| `src/chain.c` | Monte Carlo of the pair chain `(J, g)` |
| `src/landing.c` | spread of fixed odd-count classes over short intervals |
| `src/passage.c` | first-passage statistics for every start of a block |
| `src/descent_bound.py` | numerical value of the bound of Theorem 5 in `notes/first-passage.md` |
| `src/descent_bound2.py` | the same for the refined Theorem 8, levels chosen stage by stage |
| `src/branch_corr.py` | dependence between the two feeds of a branch point, by residue mod 9 |
| `src/funnel.py` | where the starts of a short window land (Corollary 13) |
| `src/coalesce.py` | distinct values of a window at each depth of descent, and the probability of a common value |
| `src/constant_heuristic.py` | the heuristic for the constant of the meeting tail, with the octave law's residue classes (from the fourteenth review) |
| `src/check_plateau.py` | the plateau handoff's worked examples, constants, parity-count range, stopping-time sieve, and the backward sieve on a least counterexample |
| `src/first_passage_pairs.c` | how often two random starts have the same first odd point below `z` |
| `src/subwindow.py` | how often two members of a sub-window reach its floor synchronously (Proposition 16) |
| `src/floor.c` | the same for single windows up to `2^34` starts: common pair, common value, largest share |
| `src/syracuse_mix.py`, `src/syracuse_sum.py` | exact Syracuse laws modulo `3^n` and their fine-scale oscillation |
| `src/joint_mix.py` | exact joint law of the Syracuse offset modulo `3^n` and of the sum of the valuations |
| `src/offset_extra.py` | the offset of `n` steps modulo `3^(n+e)` (Theorem 36 of `notes/window-mixing.md`) |
| `src/stages.c` | sums of valuations over successive stages for every odd member of a window |
| `src/steps_clt.py` | the number of Syracuse steps to 1, or down to the floor of a window, against the normal law |
| `src/inv_density.c` | proportion of an invariant set by scale: mean-value relation, spectrum, residue classes, fine sampling, weighted average |
| `src/levels.c`, `src/levels_report.py` | the levels of the tree of an odd root: reciprocal sums, the phase measure, blocks with exactly `R` steps, the one-step relation level by level (Lemma 45 to Theorem 47 of `notes/window-mixing.md`) |
| `src/three_counts.py`, `src/three_mean.c` | Proposition 49 on real windows (the error of the one-window form of the three counts), and the mean of the signed three-count against the density of the step count |
| `src/tree_gap.c`, `src/tree_gap_big.py` | two trees inside `3n + 1`: the three-count with true fates for the orbits through a root against the rest, directly up to 110 binary digits, and from `bin/win ... root` at any height |
| `src/syracuse_atoms.py` | the point masses of `Syrac(Z/3^n)` at a few integers, against the sums over the levels of their trees (Proposition 51) |
| `src/tree_band.py` | the same three-count by window length, over all windows and inside a band, from `bin/win ... root` |
| `src/octave.py` | visits of real orbits to an octave by residue class modulo 9, against the Syracuse law (Theorem 54) |
| `src/returns.py` | how often a real orbit comes back to an octave from a factor `2^beta` below it, and how often it climbs by a factor `2^beta` (Theorem 58, Corollary 59) |
| `src/octave_share.py` | the visits to an octave against the tree of the orbit (roots 5, 7, 17, 85): the mean of `1_G min(g, M)` against the proportion of `G` times the mean of `min(g, M)` (Theorem 62 (d)) |
| `src/levels_profile.py` | the proportion of a block with exactly `j` steps, sampled directly (`bin/levels profile`), against the main term of Theorem 47; the centre of a level |
| `src/neg_descent.py` | mirror-map windows relabelled by descent |
| `src/analyze_win.py`, `src/analyze_neg.py`, `src/flux_law.py` | band averages from window files |
| `src/run_grid.sh`, `src/summarize.py` | the full grid and its tables |

## Running

    make
    python3 src/check_handoff.py
    python3 src/check_win.py
    bin/pair 1 10 58 8 2000000 1          # P(r(n) != r(n+1)) by height
    bin/chain 65536 400000 1              # sqrt(t) * P(not met by t)
    bin/win 1 4096 64 100000 1 w.txt      # 100000 windows of 4096-bit starts, L = 64
    python3 src/analyze_win.py w.txt 0.4 0.6
    bin/win -1 4096 64 100000 1 m.txt     # the mirror map
    python3 src/analyze_neg.py m.txt 0.4 0.6

    bin/landing 64 16 600 0               # spread of the class with 32 odd steps in 64 ticks
    bin/passage 26 18                     # first passage of all 26-bit starts below 2^18
    python3 src/descent_bound.py 1000000  # Theorem 5 evaluated for million-bit starts
    python3 src/descent_bound2.py 10000   # Theorem 8: height reached by all but 2^-10 of the starts
    python3 src/descent_bound2.py 10000 0 # the same, asking only for a bound below the block size
    python3 src/descent_bound2.py 10000 -10 --window   # Theorem 12 for any 2^10000 consecutive integers
    python3 src/funnel.py 200 20 6        # 2^20 consecutive 200-bit starts land on about 6600 integers
    python3 src/coalesce.py 300 18 7      # how a window coalesces, depth by depth
    python3 src/subwindow.py 40 20 4      # two members of a sub-window with the same (odd steps, ticks) at its floor
    bin/floor 24 16                       # the same for 16 windows of 2^24 starts each
    python3 src/syracuse_mix.py 13        # Syracuse law modulo 3^n: density, second moment, oscillation
    python3 src/steps_clt.py 400 4000     # odd steps to 1 for 400-bit starts against the normal law
    bin/stages 26 7 30 9 7 5              # three stages on a window of 2^26 at a random 56-bit height
    bin/inv_density 28 5                  # proportion of orbits through 5 by scale, and the mean-value relation
    bin/inv_density 28 5 spectrum         # its oscillations in log2 of the scale against the predicted decay
    bin/inv_density 28 7 classes 27       # the same proportion in each residue class modulo 27
    bin/inv_density 28 5 fine 26 512      # the proportion on [2^L, 2^(L+1)) for L = 26 ... 27 (second figure of the report)
    bin/inv_density 28 5 average          # the weighted average of Theorem 32 next to the raw proportion
    bin/levels sum 26 60                  # sum of 1/N over each level of the tree of 1, odd N < 2^26
    bin/levels sample 30 126 20000000 5   # the part above 2^30 for the tree of 5, from 2 * 10^7 random starts
    bin/levels block 26                   # how many odd N of [2^26, 2^27) need exactly R odd steps
    python3 src/levels_report.py          # the tables of the section "The levels of a tree" (several minutes)
    python3 src/three_counts.py           # the one-window form of the three counts on real windows
    bin/three_mean 60 2000000             # mean signed three-count over the density of the count
    bin/win 1 4096 64 100000 11 w.txt 7 && python3 src/tree_gap_big.py w.txt   # two trees: orbits through 7 against the rest

A window file has one line per window: the odd-step counts of `D`, `2D`, `3D` as `count:members`
lists separated by `|`. For the mirror map the key is `1000000 * cycle + count`.
