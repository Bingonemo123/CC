# The band average of Section 4: what it measures and why the missing factor is not there

This note reports work on the "first priority" of the handoff (*Collatz research handoff —
Counting by odd steps with unrestricted trajectory height*, Section 7): the average `E_i` of
Section 4, at one fixed old resolution, with gains and losses kept together inside each window.

Status in one paragraph. The finite identities of the handoff are correct (checked by brute
force). The missing estimate `E_i <= M / (sqrt(i) (ln i)^2)` is **not proved here, and the
evidence is that it cannot be proved in its present form**: measured on exact window data up to
65536-bit starts, the band average equals a constant times the probability that the odd-step
count *equals* the budget, `E_i(R, R+2) ~ 4.3 * P(r = R)`. The factor `(ln i)^2` is therefore
available only when the budget sits where almost every start of the level has already been
found, which is the statement the argument is meant to deliver. In the mirror map `3n - 1`,
where three basins coexist and the conclusion is false, the same average with true fates stays
at `0.23 / sqrt(i)`; every ingredient of the present method is blind to the sign. What is
missing is not a logarithm but an input that tells the two maps apart.

Later additions. The multiplicative landing statement that §4.4 and §5 identify as the open
step **is proved, with a polylogarithmic loss, in `notes/first-passage.md`**, by an interval
count on first-passage trees. It gives: all but a vanishing proportion of `n` (natural
density, with a rate) have an iterate below `(log n)^p`, for every `p > 9.9911...`. It also shows
where the programme really stops: not at the mixing of large scales, which Section 4 is
about, but at bounded heights, where the only available input is `2^(-0.05 l)` for `l`-bit
numbers. §5 and §6 have been revised accordingly.

The same count works for the starts of any window `[X, X + H)`, with `X` arbitrarily large
(`notes/first-passage.md`, Corollary 13): almost all of them come down by the factor `H`, to
`(X/H)(log H)^p`, and on the way the window funnels through polylogarithmically many integers.
For the handoff's windows `D = [x, x + L)` this is an exact reduction: outside `o(L)` starts,
`r(n) = o(n) + r(y(n))` with `y(n)` one of about `(log L)^{10.5}` integers at height `x/L`
and `o(n)` within `O(sqrt(log L loglog L))` of `2.41 log2 L`. It does not estimate `r`; it says
how little of a window's information survives the first `log2 L` binary digits of descent.
Like every bound of that note it is asymptotic: with exact tails it beats plain parity
counting from windows of about `2^650` integers. The handoff's windows (`L = 64` to `4096` in the data of §3) are
far below that; there the funnel is an observed fact (`src/funnel.py`, `src/coalesce.py`), not
a consequence of the corollary.

A literature search then showed that the descent theorem for full blocks **is not new**: it is in a preprint
of 2026 with the same critical exponent, and stronger statements (natural density for any
threshold, positive lower density of the tree of 1, a sharp coalescence estimate for pairs)
are claimed in other preprints of 2026. None of them could be read from this environment.
`notes/literature-2026.md` lists them and says what they mean for the handoff. The most
important point: by one of these claims, "the tree of 1 has density one" would be equivalent
to the conjecture itself.

Later still (December 2026): `notes/window-mixing.md`. Tao's paper and the coalescence
preprint of Petojević and Tamura could then be read. The note takes three statements from
Tao's paper as they stand (among them its main estimate, Proposition 7.3), proves a version
of his fine-scale mixing that holds jointly with the sum of the valuations, and transfers
it to windows. Given those three statements it proves:

* in every window `[X, X + H)`, however large `X` is, all but a proportion `C_A (log Z)^{-A}`
  of the members have an iterate below `(X/H) Z` (the polylogarithmic height of
  `notes/first-passage.md` becomes any slowly growing `Z`);
* the number of odd steps that a window of `2^h` odd integers needs to come down is
  asymptotically normal, with mean `2.409 h` and standard deviation `5.289 sqrt(h)`;
* every set that is a union of trees has a natural density, and the relation of §2.4
  holds with an error `C_A (ln X)^{-A}` for every `A`, with no pair estimate;
* for the handoff's counts on a dyadic block: the proportion that reaches 1 within
  `h/delta + w sqrt(2h/delta^3)` odd steps tends to `d_1 Phi(w)`, where `d_1` is the natural
  density of the tree of 1 and `Phi` the normal distribution function. So the density of
  `r` that §3.3 measures is proved to be the normal one, at the level of the distribution
  function, with the single unknown `d_1`;
* a union of trees has equal shares in the residue classes modulo `3^k` up to
  `C_A (ln X)^{-A}` for every `A`. Equal shares for all moduli, up to `(ln X)^{-1/2}`, are
  in the Petojević and Tamura preprint; the better rate is asked for there as an open
  problem;
* the proportion of the odd integers up to `X` in a union of trees is within
  `C (ln X)^{-1/28.6}` of its density, with `C` independent of the set. The exponent comes
  from how well `log2 3` is approximated by rationals, and no argument of this kind gives
  more than `(ln X)^{-1/2}`.

* the density of `r` itself, not only its distribution function: the proportion of the
  block `[2^L, 2^(L+1))` with exactly `R` odd steps is a normal density in `L` times a
  fixed function `Psi` of the fractional part of `L + R log2 3`, up to an error that is
  small in the mean over `L` (Theorem 47 there). Measured, `Psi` runs between 0.76 and
  1.23 times its mean, so `P(r = R)` on a block rises and falls by a quarter from one
  budget to the next. In the relation `E_i(R, R+2) ~ 4.3 P(r = R)` of §3.3 the right side
  is therefore not a smooth function of `R`; the tables of §3.3 average over ranges of
  `R` and do not show it;
* for every tree, the sum of `1/N` over the starts that reach the root in exactly `j` odd
  steps (the reciprocal layer mass of the handoff's "other results") converges, to
  `(1/2) ln(4/3) = 0.1438` times the density of the tree (Theorem 46 there). For the
  tree of 1 and a second tree together the limits add up to at most `0.1438`. Measured:
  `0.14384` for the tree of 1 at the levels 130 to 150; `0.1349` and `0.0275` for the
  trees of 5 and 7, whose densities are `0.9377` and `0.191`;
* the three counts of a window can be put inside the window `2D` (Proposition 49 there):
  `C_S(3D) = 3 O_{S+1}` and so
  `C_R(D) + C_R(2D) - C_S(3D) = 2 (Ev_R - O_R) - 3 (O_{S+1} - O_R)`, up to an error that is
  `O_A(L (log L)^{-A})` for every single window, where `Ev_T` and `O_T` count the hits at
  budget `T` among the even and the odd members of `2D`. This replaces the two comparison
  edges of §2.1 by the one neighbour pair `(2n, 2n + 1)`. An odd member needs on average
  `2/delta = 4.82` more odd steps than its even neighbour, so the mean of the signed count
  over all windows is `(9.64 - 3 (S + 1 - R)) P(r = R)`: positive at `S = R + 2`, negative
  from `S = R + 3` on (measured at 60 bits: `0.72` and `-2.29` times `P(r = R)`; predicted
  `0.64` and `-2.36`). This mean is over all windows, not over the band of §3;
* two real trees of the map `3n + 1` can be used in the place of the mirror map of §3.5.
  The orbits through 7 have density `0.19`, the rest of the tree of 1 has `0.81`, and all
  fates are known. With true fates the three-counts of a set and of its complement are
  exact negatives of each other. Measured (`bin/win` with a root, `src/tree_gap_big.py`,
  `src/tree_band.py`), windows of length 64 at `K` binary digits: the mean shortfall of
  each of the two sets is `0.0270, 0.0158, 0.0081, 0.0043, 0.0022` at `K` = 256, 1024, 4096,
  16384, 65536, that is `0.56/sqrt(K)` for `K >= 16384`, with no further decay. The constant
  falls with the window length (at `K = 256`: `0.61, 0.44, 0.35, 0.30, 0.28, 0.26` for
  `L = 16, ..., 16384`), and so does the mean inside a band, which at a fixed length does
  not decay with `K` (band [0.4, 0.6], both signs together, `L = 64`: `0.18, 0.21, 0.23`
  times `1/sqrt(K)` at `K = 256, 1024, 4096`). These are fixed lengths; the handoff's
  windows grow with the height, and at large heights its lengths were not reached. So
  the measurements do not show that the handoff's inequality fails for the tree of 7.
  (An earlier version of this item said that it is "therefore false"; an independent
  review corrected that.) What holds is conditional: `P(7)` has a natural density `d`,
  and if the handoff's Steps 2 to 5 are valid, the inequality cannot hold with true
  fates both for `P(7)` and for its complement unless `d` is 0 or 1 (measured: `0.19`). In
  that case a proof for the tree of 1 must use a property that these two sets lack;
* the point mass at `a` of the Syracuse random variable `Syrac(Z/3^n Z)` of Tao's paper is
  the sum of `2^{-v}` over the level `n` of the tree of `a` (`v` the number of halvings),
  and `3^n 2^{-v}` is `a/N` times a factor at most 1 (Proposition 51 there). With
  Theorem 46 this gives `d(P(a)) >= (2/(a ln(4/3))) limsup 3^n P(Syrac = a mod 3^n)` for
  `a` not on a cycle, and `d_1 >= (1/(2 ln(4/3))) limsup 3^n P(Syrac = 1 mod 3^n)`
  (Corollary 52): a tree has positive density as soon as the point mass at its root does
  not fall below the order `3^{-n}`. No lower bound of that kind is proved;
* the mean number of visits of an orbit to an octave `[y, 2y)`, by residue class `r`
  modulo `3^k`, exists and is in the limit `y -> infinity` at least
  `(ln 2/ln(4/3)) P(Syrac(Z/3^k Z) = r)` for the odd points, and twice that for all
  points of the orbit of `n -> n/2, (3n+1)/2` (Theorem 54 there). The proof follows an
  orbit from a block a little above the octave, for which the density statement of
  Theorem 32 is shown to hold already (Lemma 53), through the steps that are modelled
  exactly. This is the lower half of the octave law conjectured by Pratiher
  (arXiv:1608.03600v8). In the tree picture: the trees rooted at the odd numbers of an
  octave have densities that add up to at least `2.409 - o(1)`, and the preimages of an
  octave under many Syracuse steps carry at least its harmonic mass. Measured on real
  orbits, the two sides agree to the sampling error from `2^30` on;
* the upper half of the octave law is a statement about the unbounded orbits
  (Theorem 58 and Corollary 59 there). Let `D` be the set of the odd `N` with an unbounded
  orbit; it has a natural density `d(D)`. For the number of orbit points in `[y, 2y)` cut
  off at a fixed `M`, the mean is at most `2/delta + M d(D) + o(1)` and at least
  `2/delta + d(D) - eps(M) - o(1)` as `y -> infinity`, with `eps(M) -> 0`. So the octave law for
  cut-off counts is equivalent to `d(D) = 0`, and Pratiher's conjecture implies
  `d(D) = 0`. The proof shows that bounded orbits do not come back: the bounded orbits
  with a point `>= y` after a point below `y 2^{-sqrt(log2 y)/2}` have a density that tends
  to 0; and almost every `N` has an unbounded orbit or one that stays below
  `N 2^{2 (log2 N)^{1/8} + 1}`. The tools are a bound for the proportion of a set in a
  block by its density (Lemma 56) and the density relation run downwards for sets that
  are invariant only below a threshold, with the martingale `2^{Lambda_k}` of the walk
  (Lemma 57). Whether `d(D) = 0` is not known; if predecessor sets have positive lower
  density, as Mazur's preprint states (read; it rests on an earlier paper of his, also
  read, with its counting steps and arithmetic checked but not every estimate), `d(D) = 0`
  holds exactly when no orbit is
  unbounded. Measured: real orbits return from a
  factor `2^beta` below with frequency `0.6 * 2^{-beta}` to `0.7 * 2^{-beta}` (`src/returns.py`).
  *Why the tools here stop short of `d(D) = 0`* (reasoned, not a theorem). Write `mu(a)` for
  the density of the starts whose orbit passes through `a`; it exists (remark after
  Theorem 32 there). If an orbit `o_0, o_1, ...` is unbounded, then the sets of starts through
  `o_j` increase with `j`, and by Mazur's theorem (applied at a point `≡ 2 mod 3`) they have
  positive lower density, so `mu(o_j) >= c > 0` for all large `j`: one point at every large
  height carries a fixed proportion of all orbits. On average a point of `[y, 2y)` carries
  much less: the masses `mu(a)` of the odd `a` in the octave add up to the mean number of
  orbit points there, which is bounded below by about 2.409 (Theorem 54 there) and is
  expected to be bounded above as well, so the average is of order `1/y`. Excluding
  unbounded orbits would therefore follow from `mu(a) -> 0` as `a -> infinity`. But `mu(a)`
  is a sum, over the number `n` of odd steps, of the probabilities that the `n`-step offset
  takes one given value modulo `3^n`. Tao's mixing (and everything here built on it) bounds
  the offset modulo `3^n` in total variation, with an error far above the main term `3^{-n}`
  of a single value, and so gives no upper bound for `mu(a)` in terms of `a` that tends to 0;
  the same holds for every map `3n + k` (section 4.3). Asymptotically, Theorem 58 of
  `notes/window-mixing.md` gives `limsup mu(a) <= d(D)`, with `D` the unbounded orbits, which is
  void if `d(D) > 0`. For every single `a` there is a bound in terms of the least number `m(a)`
  whose orbit contains `a`: `mu(a) <= C_A (log(m(a) + 1))^{-A}` for every `A` (Corollary 65
  there, from a bound on the first passage below a level, Theorem 64; reviewed
  independently). In terms of `a` alone, `mu(a) -> 0` is, given Mazur's theorem, equivalent to
  the absence of unbounded orbits (Corollary 66 there), and `mu(a)` is small exactly when
  `m(a)` is large. Measured in the octaves at `2^20`, `2^24` and `2^28`: the largest `mu(a)` of
  an octave `[y, 2y)` is between `2.2 y^{-1/2}` and `2.7 y^{-1/2}`, at points of the orbits of path records (4255,
  26623, 113383), as the random-walk model of Lagarias and Weiss predicts; and in the mean over
  each class of the ratio `a/m(a)`, `mu(a)` is the octave law's `10.4 rho(a)/a`. A second route meets the same wall. By Tao's theorem in
  natural density almost every orbit passes below `y 2^{-beta}`, and an orbit in `D` then
  comes back above `y`; so `d(D)` is at most `o(1)` plus the density `R(y, beta)` of the
  starts whose orbit returns from below `y 2^{-beta}` to above `y`. For the random walk the
  return has probability about `2^{-beta}`, and `R(y, beta) <= C 2^{-beta} + o(1)` would give
  `d(D) = 0`. But `D` is invariant, so the passage point is in `D` exactly when the start
  is, and `R(y, beta) >= d(D)` identically: the bound returns `d(D)` itself. Every argument
  that sees `D` only as an invariant set of some density has this defect. Theorem 58 there
  avoids it for bounded orbits because it works with the sets of the orbits that stay below
  a fixed height, which are invariant only below that height and cannot climb above it by
  definition; `D` is the part that no such set covers.
- **Every invariant set of bounded orbits has, in the limit, its share of every octave**
  (Proposition 60, Lemma 61, Theorem 62, Corollary 63; eleventh review: no error, one gap
  between the results and their summaries, repaired). It uses the pair estimate of the
  handoff's Step 1 in the form: for most starts, two starts at a small distance have
  orbits that meet; this is proved in `notes/pair-chain.md`. For every set `G` of odd
  integers such that every odd `N >= N_0` is in `G` exactly when `Syr(N)` is, the mean of
  `1_G(N) min(g_y(N), M)` lies, in the limit, between `d(G) (2 rho(r)/delta - eps(M))` and
  `d(G) 2 rho(r)/delta + M d(G cap D)`, and if `d(G cap D) = 0` it is `d(G)` times a number
  that does not depend on `G`, up to `o(1)`. So the cut-off octave law holds on every set
  of bounded orbits with the factor `d(G)`, in each residue class modulo a power of 3 the
  mean count per member is, in the limit, the same for all such sets of positive
  density, and the excess of the previous item sits on the unbounded orbits alone. The exact step
  is Proposition 60: on a block of `2^beta` integers an invariant set is independent of the
  first `sigma` parities up to the proportion of the pairs at distance below `2^sigma` that
  have not met within `beta` ticks. The proof is not effective (its parameters exist only
  for `log2 y` above about 9000, and its bound is below 1 only far above that). Measured
  at `2^30` and `2^45` on `10^6` orbits each (`src/octave_share.py`): the tree of 5, 7, 17
  or 85 and the cut-off count are uncorrelated within 2.1 standard errors. This uses both
  trees at once, and in the limit the outcome is negative for this kind of statistic: it
  cannot tell one tree of positive density from another.
- **The pair estimate, and what it gives for two trees in a window** (`notes/pair-chain.md`).
  The handoff's Step 1 is proved there in full, with the rate
  `f_t(c) <= C sqrt( (1 + log2(2 + |c|))/t )` (Theorem 3; statement and mechanism from
  Petojević and Tamura, Theorem 13.19; `C` not computed), and in the handoff's form on
  progressions (Corollary 5). The part without a rate and the rate with Corollaries 4 to
  6 have each had an independent review (no error in the proofs; one statement and
  several remarks corrected). Corollary 4: two sets
  closed under the map are almost never both present in a window of `W` consecutive
  integers at the height `x` if `W sqrt(log W) << sqrt(log x)`. Corollary 6: a closed set of
  positive density has runs of that length, and if every run of a bounded number of
  consecutive integers contains a start that reaches 1, almost every integer reaches 1.
  With Mazur's theorem on predecessor sets (read; its elementary part checked, its
  analytic input from an earlier paper, also read, with its counting steps and arithmetic
  checked but not every estimate), bounded gaps between
  the starts that reach 1 would give the conjecture. The handoff's Section 3 gives one
  such start in every `[A, 4A/3)` (as a case of its construction for every target; for the
  target 1 this is trivial); with Mazur's positive density of the tree of 1 and the
  rate of Theorem 43 of `notes/window-mixing.md` there is one in every
  `[X, X + X (log X)^{-0.0375})` for large `X`, and if some integer does not reach 1, also one
  that does not (Corollary 8 of `notes/pair-chain.md`; for the tree of 1 alone the numbers
  `2^j m`, `m < 2^71`, give more below `log X = 2^1862`). All of this holds for every closed set, and for
  `3n - 1` too, so it says how two trees would lie, not that there is one.

None of this bounds `d_1` from below. (Mazur's preprint on convergence in logarithmic time
states an explicit positive lower density of the tree of 1; with Theorem 32, `d_1` would then
exist and be positive. Every step of its qualitative statement (Sections 2 to 7) has been
checked here from Tao's Proposition 1.14, with no error found; its explicit constants
(Section 8) and its Lean formalization were not checked. See `notes/literature-2026.md`.) The proofs have been reviewed independently, part by
part; the status of each review is at the end of that note (all items have been reviewed;
the last one, the share of an invariant set, in an eleventh review that found no error
and one gap between the results and their summaries, which is repaired). The pair
estimate of the handoff's Step 1 is proved in `notes/pair-chain.md`, following the
Petojević and Tamura preprint; its part without a rate has been reviewed.

Everything below is marked as **exact** (proved or brute-force checked), **measured**
(Monte Carlo with exact arithmetic), or **heuristic**.

Notation follows the handoff: `r(n)` is the number of odd steps before the first visit to 1,
`f_R(n) = 1[r(n) <= R]`, `C_R(D)` the number of hits in `D`, and for `D = [x, x+L)` the windows
`2D = [2x, 2x+2L)`, `3D = [3x, 3x+3L)`. `T` is the shortcut map (`n/2` or `(3n+1)/2`); one
application is a *tick*. A start with `K` bits lies in half-level `i ~ 2K`.

---

## 1. What was checked exactly

`src/check_handoff.py` (all pass):

| Handoff | Claim | Result |
|---|---|---|
| §1 | table for `D = [8,10)` at budgets 1, 2, 3 | (1,1,0), (1,1,2), (1,2,2) |
| §2 | cumulative counts at cutoff 10, budgets 0..6 | 4, 6, 8, 8, 8, 9, 10 |
| §2 | `X = 100, R = 5`: 47 misses = 6 late + 41 timely with missed landing | confirmed |
| §2 | first descent of 7 is to 5 after four odd steps | confirmed |
| §5 | `f_R(2n) = f_R(n)`, `f_R(2n+1) = f_{R-1}(3n+2)` | confirmed |
| §5 | signed identity, monotone third term, loss table | confirmed |
| §5 | `e_{R,R}(a) = f_R(8a)(1 - f_{R+1}(8a+1))` | confirmed |
| §3 | a predecessor of `f` in every `[A, 4A/3)` once `A >= 64 f` | confirmed on a finite range |
| §7 | greedy branch from 5: 5, 13, 17, 11, 7, 37 | confirmed |

The window engine (`src/big.h`, `src/win.c`) computes `r` for every member of `D`, `2D`, `3D`
with multi-limb integers and no height restriction. `src/check_win.py` regenerates the same
windows in Python and compares all records (both maps, 40 to 2000 bits): identical.

Not checked: Steps 2 to 5 of Section 6 and the drafts they cite (the `.md` files are not in
this repository), and the external density result of Step 6 (see §7 below).

---

## 2. Exact structure

### 2.1 Where the demand sits

**Exact.** For every window and all budgets `S >= R - 1`,

    C_R(D) + C_R(2D) - C_S(3D)
        = sum over n in D of  [ f_R(n) - f_S(3n) ] + [ f_R(n) - f_S(3n+1) ]
                              - [ f_S(3n+2) - f_{R-1}(3n+2) ].

The last bracket is a credit. Each unit of demand sits on one *comparison edge* `n -> 3n` or
`n -> 3n+1`. By the handoff's table both edges reduce to the neighbour pair `(8a, 8a+1)`:
`r(8a) = r(a)` and `r(8a+1) = 1 + r(6a+1)`. If the trajectories of `8a` and `8a+1` meet with the
same tick count and the same number of odd steps, then `r(6a+1) = r(a) - 1` and the edge costs
nothing at any `S >= R - 1`. So the new hits a window requires in `3D` are counted exactly by
its comparison edges whose two ends have **not** met, whose lower end is a hit at `R` and whose
upper end is not yet a hit at `S`, less the gains (edges the other way round, and the credit).
A window all of whose edges have met requires none.

### 2.2 The pair chain

Take two shortcut trajectories and write, at a given tick, `u` for the one with fewer odd steps
so far, `v` for the other, `J >= 0` for the difference of the odd-step counts and
`g = v - 3^J u`. One tick acts on `(J, g)` as follows.

| `g` | parity of `u` | new `J` | new `g` |
|---|---|---|---|
| even | even | `J` | `g/2` |
| even | odd | `J` | `(3g + 1 - 3^J)/2` |
| odd | even | `J + 1` | `(3g + 1)/2` |
| odd | odd, `J >= 1` | `J - 1` | `(g - 3^(J-1))/2` |
| odd | odd, `J = 0` | `1` (roles swap) | `(1 - 3g)/2` |

**Exact** (checked against direct iteration, check N2):

1. `(J, g)` depends on `u` only through its parity, so for a start `n` drawn uniformly from any
   `2^T` consecutive integers the chain for the pair `(n, n+h)` during the first `T` ticks is
   driven by `T` independent fair bits. Nothing is being modelled in that range.
2. `J` moves exactly at the ticks where `g` is odd, and then goes up or down according to a
   fresh fair bit. Read at its moving times, `J` is a simple symmetric random walk.
3. The two trajectories meet synchronously exactly when the chain steps from `J = 1` to
   `J = 0` out of `g = 1`. In particular a meeting needs a return of the walk to 0.

**Theorem 1 (floor for synchronous meeting; exact).** Let `h` be odd, `T >= 2`,
`m = floor(T/2)`. Among any `2^T` consecutive positive integers `n`, the proportion for which
the trajectories of `n` and `n + h` have not met synchronously within `T` ticks is at least

    binom(2m, m) / 4^m  >=  1 / (2 sqrt(m)),      asymptotically  0.80 / sqrt(T).

*Proof.* `g = h` is odd at tick 0, so the walk leaves 0 at once. By point 3 a meeting needs a
return to 0, the walk makes at most `T` moves in `T` ticks, and a simple random walk avoids 0
during its first `2m` steps with probability `binom(2m, m)/4^m`. ∎

For even `h = 2^k h'` the first `k` ticks are spent halving and the same bound holds with
`T - k`. Check N3 confirms the inequality on full residue systems for `T` up to 18.

So the order `1/sqrt(ln N)` of the handoff's pair estimate is the true order of what
synchronous meeting inside the exact range can give. **No sharpening of Step 1 can supply a
power of `ln i`.**

**Measured** (`bin/chain`, exact big-integer chain, 4·10^5 samples):

| pair | `sqrt(t) * P(not met by t)` at `t` = 4096, 16384, 65536 |
|---|---|
| `(n, n+1)` | 10.30, 10.95, 11.04 |
| `(n, n+3)` | 14.8 at 16384 |
| edge `(n, 3n)` | 13.6 at 16384 |
| edge `(n, 3n+1)` | 8.2 at 16384 |

`J` moves on half of the ticks. Among pairs that have not met, the sign of `J` is balanced for
`(n, n+1)`, and `E|J| ~ 0.83 sqrt(t)`. For 64-bit starts the direct count (`bin/pair`) gives
`P(r(n) != r(n+1))` = 0.62, 0.52, 0.48, 0.45, 0.43, 0.42, 0.40 at `n ~ 2^10, 2^18, ..., 2^58`,
which fits `1/(1 + 0.09 sqrt(ticks))` with `ticks ~ 4.82 log2 n`, the same constant.

**Why the matching upper bound holds (outline, not a full proof here).** The handoff cites
`synchronized.md` for it. The three facts one needs are visible in the table. (a) Every tick
multiplies `|g|` by about `1/2` or `3/2` with equal probability and adds a term of size at most
`3^J`, while a move of `J` changes `3^J` by a factor 3 in a fair direction; hence
`log(|g| + 3^J) - J log 3` has drift `log(sqrt(3)/2) < 0` whenever it is large, and `|g| / 3^J`
is tight after a burn-in of order `ln h` ticks (this is the source of `1 + ln h`). (b) From any
state a meeting can be steered: halve `g` until it is odd, step `J` down, repeat until `J <= 1`;
then alternate "up from 0" and "halve at 1 until odd, step down", which replaces an odd `g` at
`J = 0` by at most `(3|g| + 3)/4`, until `|g| <= 3`, from where a short explicit path reaches
`g = 1` at `J = 1` and meets (for instance `(0,1) -> (1,2) -> (1,1) -> met`). The path has
length `O(J + log|g| + 1)`, so every visit of the walk to `{0, 1}` with `|g|` bounded meets with
probability bounded below. (c) A simple random walk makes fewer than `k` visits to 0 in `N`
steps with probability `O(k / sqrt(N))`.

### 2.3 Neighbour differences move between scales without error

**Exact** (check N1). With `Delta(n) = r(n+1) - r(n)`, for all `k >= 1`:

    Delta(4k+1) = Delta(3k+1),      Delta(4k+2) = Delta(6k+4),      Delta(8k+4) = 0,
    Delta(8k)   = 1 + r(6k+1) - r(k).

The set where neighbours disagree is carried exactly from scale `4X` to `3X` on one residue
class and to `6X` on another, never appears on `4 mod 8`, and on `0 mod 8` is the edge of §2.1.
These relations hold verbatim for eventual fates and (with the obvious sign changes) for
`3n - 1`.

### 2.4 Shell densities are harmonic for the Collatz log-walk

**Exact given the pair estimate.** Let `B` be any set with `n in B <=> T(n) in B` (a union of
trees) and `d(X) = #(B ∩ [X, 2X)) / X`. Even members of `[2X, 4X)` are doubles of members of
`[X, 2X)`; odd members `2m + 1` correspond to members `3m + 2` of `[3X, 6X)`, that is, to the
residue class 2 mod 3 there. Neighbours share their fate outside a set of relative size
`O(1/sqrt(ln X))`, so that class carries a third of the shell up to the same error, and

    d(2X) = ( d(X) + d(3X) ) / 2 + O( 1 / sqrt(ln X) ).

In `u = ln X` this says that `d` at `u + ln 2` is the mean of its values one step of the walk
"`-ln 2` or `+ln(3/2)`, each with probability 1/2" away. Iterating `m` steps, `d` at one scale
is a Gaussian average of `d` over scales `0.144 m` lower with spread `0.55 sqrt(m)`, up to an
error `O(m / sqrt(ln X))`. Taking `m` a little below `sqrt(ln X)` suggests (**sketch**, not
written out) that shell densities of any tree vary slowly: they cannot change by a fixed amount
over multiplicative ranges shorter than `exp((ln X)^(1/4 - eps))`.

This is all the soft information there is, and it does not force a 0–1 law. A density
`d = 1/2 + 1/2 sin(sqrt(ln X))` satisfies the relation within the stated error, and so does
every constant, such as the value 0.3257 of the tree of 1 in the mirror map.

*Later (December 2026).* For `3n + 1` the relation is now proved with the error
`C_A (ln X)^{-A}` for every `A`, in the form of one Syracuse step
(`d` at scale `X` is the mean of `d` at the scales `3X/2^a` with weights `2^{-a}`), given
the mixing estimate of Tao's paper (`notes/window-mixing.md`, Corollary 31). That error is
summable along the walk, and the renewal theorem then gives a limit: every union of trees
has a natural density (Theorem 32 there). A drift like `sin(sqrt(ln X))` is excluded. What
remains is slower than it looks: the exact solutions of the relation contain oscillations
in `log2 X` of frequency `j` whenever `j log2 3` is close to an integer, and the one with
`j = 53` loses half of its size only every 143 binary digits. They are visible in the
proportion, below `2^28`, of the integers whose orbit passes through 5 (0.938, with a
ripple of `1.3 * 10^{-4}` that falls by 3% between `2^20` and `2^27`) and in the basins of
the mirror map; for the three strongest frequencies the measured decay rates agree with
the roots to three digits. These oscillations belong to the raw proportion. The weighted
average of the proportion that Theorem 32 uses removes every one of them (it is 0.93772
to 0.93778 for the orbits through 5, for `B` from 22 to 28), so they are not what stands
between a count and the density; the unknown constants are. For the raw proportion there
is a rate, `C (ln X)^{-1/28.6}` (Theorem 41 there; Theorems 43 and 44 there give the
exponent 0.0375 and, for the proportion averaged over one binary digit of the scale,
`C (ln X)^{-1/2}` without any estimate of how well `log2 3` is approximated by fractions).

---

## 3. Measurements of the band average

Setup. For `K` between 64 and 65536, windows `D = [x, x+L)` with `x` uniform among `K`-bit
integers and `L` = 16, 64, 256; 200000 windows per cell (100000 at `K` = 65536). For each window
the odd-step count of every member of `D`, `2D`, `3D` is computed exactly, and from these

    E(R, S) = mean over windows of  1[p_R(D) in J] * [C_R(D) + C_R(2D) - C_S(3D)]_+ / L

is evaluated for **every** budget `R` and a ladder of `S - R`. Here `i = 2K`. The handoff takes
`log2 L` between `w = k^(1/4)` and `2w`, which is 9 to 19 at `K` = 4096; `L` = 64 and 256 are
in or near that range. Tables: `results/*.tsv`; scripts: `src/summarize.py`, `src/flux_law.py`.

### 3.1 Bulk budgets, bounded response

`sqrt(i) * E(R, R+2)` with `R` the median of `r` at that height, `L` = 64:

| `K` | band [0.49, 0.51] | band [0.4, 0.6] | band [0.25, 0.75] | P(window pure) |
|---|---|---|---|---|
| 64 | 0.023 | 0.306 | 0.745 | 0.003 |
| 256 | 0.028 | 0.350 | 0.873 | 0.088 |
| 1024 | 0.030 | 0.397 | 0.993 | 0.354 |
| 4096 | 0.034 | 0.425 | 1.053 | 0.628 |
| 16384 | 0.033 | 0.462 | 1.137 | 0.806 |
| 65536 | 0.034 | 0.465 | 1.169 | 0.902 |

The product `sqrt(i) * E` does not decrease; it rises slowly and levels off. If the missing
estimate held at these budgets, each column would fall like `1/(ln i)^2`, by a factor 5.9
between the first and last row. For `L` = 16 and 256 the last entries of the middle column are
0.497 and 0.406.

The supremum over all budgets is within a few percent of the median value.

### 3.2 How much response is needed

Same windows, `R` at the median, band [0.4, 0.6]. `Delta_half` is the `S - R` at which the
average halves; `Delta_star` the `S - R` at which it falls below `E(R, R+2) / (ln i)^2`.

| `K` | sd of `r` | `Delta_half / sqrt(K)` | `Delta_star / sqrt(K)` |
|---|---|---|---|
| 256 | 84 | 2.9 | 13.5 |
| 1024 | 169 | 3.9 | 15.2 |
| 4096 | 338 | 4.4 | 15.5 |
| 16384 | 678 | 4.7 | 15.9 |
| 65536 | 1353 | 4.8 | 22.4 |

(`S - R` was sampled at powers of two, so the last column is interpolated coarsely.)

Raising the new budget by any bounded amount changes nothing (`E(R, R+4)/E(R, R) > 0.99` from
`K` = 4096 on). The shortfall disappears only when `S - R` exceeds 16 to 22 times `sqrt(K)`,
three to four standard deviations of `r`.

The reason is visible window by window. A window in the band is split between two lineages
(groups of members that have met) with odd-step counts `r_low < r_high`; it is in the band
exactly for `R` in `[r_low, r_high)`, and the demand is met exactly when `S >= r_high - 1`. For
two trajectories that have not met, `v ~ 3^J u`, and the one ahead by `J` odd steps needs about
`4.82 |J|` more of them, so `r_high - r_low ~ 4.82 |J|` with `|J|` of order `sqrt(ticks)`. The
measured mean gap is `8.9 sqrt(K)` at `K` = 16384 and `9.1 sqrt(K)` at `K` = 65536.

### 3.3 Dependence on the budget: the band average is the density of `r`

For each budget `R` compare `E(R, R+2)` with `rho(R) = P(r(n) = R)` at that height
(`src/flux_law.py`, `K` = 16384, `L` = 64, band [0.4, 0.6]; `z` is `R` in standard deviations
from the mean):

| `z` | −2.25 | −1.25 | −0.25 | 0.25 | 1.25 | 2.25 | 3.25 |
|---|---|---|---|---|---|---|---|
| `E / rho` | 4.5 | 4.3 | 4.4 | 4.3 | 4.2 | 3.7 | 4.0 |
| late fraction `P(r > R)` | 0.989 | 0.894 | 0.597 | 0.400 | 0.106 | 0.013 | 0.0007 |
| `sqrt(i) * E` | 0.039 | 0.211 | 0.449 | 0.440 | 0.203 | 0.034 | 0.0028 |

At `K` = 65536 the ratio is between 4.0 and 4.6 for `|z| < 2.5` (fewer windows, noisier
tails). For the thin band [0.49, 0.51] it is about 0.3.

**Measured law.** `E_i(R, R+2) ~ kappa * P(r = R)` with `kappa ~ 4.3` across six standard
deviations, hence `sum over R of E_i(R, R+2) ~ kappa`: summed over all budgets the band average
is a constant, 3.6 at `K` = 1024 and 4.3 at `K` = 16384. Being split is independent of where the
split lies: the chance `~ c sqrt(log L / K)` that a window is split times the gap `~ sqrt(K)`
is of order one.

### 3.4 Dependence on the window length

At `K` = 1024, median budget, band [0.4, 0.6]: `sqrt(i) * E` = 0.41, 0.40, 0.35, 0.30, 0.32 for
`L` = 16, 64, 256, 1024, 4096. The mean shortfall of a window in the band falls like
`0.28 / sqrt(log2 L)` while the chance of being in the band rises like `sqrt(log2 L)`. This is
the handoff's remark that the two factors trade exactly; the data show that the trade is an
equality, not only a bound.

### 3.5 The mirror map

`3n - 1` on the positive integers has the cycles through 1, 5 and 17, with basins of density
0.326, 0.325, 0.349 at every height tested. Fates are known exactly, so budgets can be taken
infinite. `sqrt(i) * E` for the basin of 1 (`E+`) and for its complement (`E-`), `L` = 64, band
[0.4, 0.6]:

| `K` | `sqrt(i) E+` | `sqrt(i) E-` | P(window pure) |
|---|---|---|---|
| 64 | 0.177 | 0.121 | 0.041 |
| 1024 | 0.227 | 0.214 | 0.533 |
| 4096 | 0.230 | 0.212 | 0.748 |
| 16384 | 0.233 | 0.234 | 0.871 |
| 65536 | 0.239 | 0.263 | 0.934 |

Both signs sit at `0.23 / sqrt(i)` and do not decay. The pair chain, the identities of
Sections 1 and 5 (with `3n + 2` replaced by `3n + 1`, and so on) and the rotation by `log2 3`
have exact analogues there, and every tree has positive density (measured). Among the steps of
the route the missing estimate is the one that visibly fails, and one must fail, because the
conclusion does.

The failure belongs to the tree, not to the map. Relabel the same mirror windows by descent: a
start is a hit at budget `R` when it has reached *some* cycle within `R` odd steps
(`src/neg_descent.py`). Then `sqrt(i) * E(R, R+2)` at the median budget is 0.408 at `K` = 1024
and 0.427 at `K` = 4096, against 0.397 and 0.425 for `3n + 1`; it falls with the budget
quantile and vanishes for large response exactly as in §3.2 and §3.3. With descent labels the
two half-lines cannot be told apart; with tree labels the mirror map has a permanent band
average.

---

## 4. Reading of the measurements

**4.1 The estimate is a statement about where the budget sits.** If the law of §3.3 persists,
the inequality `E_i <= M / (sqrt(i) (ln i)^2)` holds along a budget sequence exactly when
`P(r = R_i) <~ 1 / (sqrt(i) (ln i)^2)`. The density of `r` peaks at `0.107 / sqrt(i)`, so `R_i`
must lie about `2 sqrt(ln ln i)` standard deviations from the median. Below the median this
leaves a hit fraction of order `(ln i)^-2`, which the seed requirement `1/sqrt(ln(i+16))`
forbids. Above it, it means that all but a fraction of order `(ln i)^-2` of level `i` has been
found by budget `R_i`.

**4.2 In the real map this is true with room, but only as a tail statement.** The budget rule
`R_{i+1} >= R_i + 2` makes budgets grow by at least 2 per half-level; the typical odd-step count
grows by 1.205. If trajectories keep their typical statistics all the way down, admissible
budgets are deep in the upper tail and the late fraction is about `exp(-0.015 i)`
(**heuristic**, a binomial large deviation). But "all but a `(ln i)^-2` fraction of level `i`
reaches 1 within `R_i` odd steps" is natural density one for the tree of 1, with a rate. That is
more than Step 5 concludes. *Any proof of the missing estimate along an admissible budget
sequence already contains the conclusion it is used to derive.*

**4.3 It cannot be obtained from the present ingredients.** `3n - 1` on the positive integers
is `3n + 1` on the negative integers: one map on all of `Z`, two half-lines. The transfer
identities hold for every integer. The parity word of the first `log2 |n|` ticks is uniform on
both half-lines, and the pair chain of §2.2 does not see the sign of `u` at all (the shift `h`
becomes `-h`). So a proof of the estimate that used only the pair estimate, the identities, the
choice of windows and bands, and equidistribution of parities would apply verbatim to the
negative half-line with true fates, where the estimate is false (§3.5). The half-lines differ
only in what the small numbers do (one cycle through 1 against three through −1, −5, −17).

The scope of this test should be stated carefully. It rules out any proof that would work for
an arbitrary union of trees with a seed, and the route as described in the handoff is of that
kind: the seed requirement is met by the tree of 1 in the mirror map (density 0.326), and
nothing else in Sections 4 to 6 refers to small numbers. It does not rule out a proof that
uses the one fact the mirror tree lacks: on the positive side **every** start below the
verified bound is a hit. With that fact "hit" means "the trajectory has come down below the
bound", "late" becomes a statement about descent times, and both half-lines behave alike. That
is the setting of Terras, Korec and Tao, and its obstacle is the one in §5.

*Positive rationals.* The mirror map is not the only test, and the sign is not what matters.
For odd `k` prime to 3, `x -> x/2` or `(3x + 1)/2` on the positive rationals with denominator
`k` is the map `T_k(n) = n/2` or `(3n + k)/2` on the positive integers prime to `k`, through
`x = n/k` (Lagarias, *The set of rational cycles for the 3x+1 problem*, Acta Arith. 56 (1990),
quoted from memory, studies its cycles). The `n`-step offset of `T_k` is `k` times that of
`T`, so Tao's mixing modulo powers of 3 holds for `T_k` as it stands, and the density
statements of `notes/window-mixing.md` should hold with the same proofs, since `+1` enters
them only through the offset (not checked line by line). In the pair chain the `+1`
enters the rules of Lemma 1 of `notes/pair-chain.md`: for `T_k` they hold with the terms
of the new values of `g` that do not contain `g` multiplied by `k` (tested on `7 * 10^5`
transitions for `k = -1, 1, 5, 7, 11, 13` by `src/check_pair_chain_k.py`), and the meeting state is `g = k` with `J = 1`; whether the
estimates of that note carry over, with constants depending on `k`, and whether Mazur's
theorems do, was not checked. Census of all `n <= 5 * 10^6` prime to `k`
(`src/basins_3npk.c`), shares of the basins by the least member of their cycle:

| `k` | cycles | shares | least `n` outside the basin of 1 |
|---|---|---|---|
| 5 | 5 | 0.176, 0.622, 0.116, 0.041, 0.046 (cycles from 1, 19, 23, 187, 347) | 3 |
| 11 | 2 | 0.217, 0.783 (from 1, 13) | 3 |
| 13 | 9 | 0.517 (from 1), eight more between 0.015 and 0.273 | 19 |
| 61 | 2 | 0.950, 0.050 (from 1, 235) | 175 |
| 7, 19, 31, 41, 43, 49, 53 | 1 | 1 | none below `5 * 10^6` |

Among the 21 admissible `k <= 61` (`k = 1` included), 13 have more than one basin at this
range; every basin found has a share of at least 0.003, which changes by less than 0.004
between the ranges `2 * 10^5` and `5 * 10^6`; and in every case the least start outside the
basin of 1 is below `3k`. So on the positive
half-line, with the same mixing, several trees of positive density are the common case; the
integers (`k = 1`) differ from these maps only in the archimedean term `+1` against `+k`,
that is, in what happens at heights of order `k`. An argument that is insensitive to the
value of `k` (the arguments of `notes/window-mixing.md`, and those of
`notes/pair-chain.md` if they carry over as the form of the chain suggests) cannot show that
there is only one tree. What it can
still aim at is the part of the conjecture that is expected for every `k`: that no orbit is
unbounded, which by Corollary 59 of `notes/window-mixing.md` is the octave law, given
Mazur's theorem. The rest, that there is no second cycle, is a Diophantine statement about
`2^K - 3^k` and depends on `k`.

**4.4 Why the gap is exactly `(ln i)^2`.** Write a start as `n = 2^t a + b`. The first `t`
ticks depend on `b` alone and send the class of `b` affinely onto a class modulo `3^o`:
`T^t(n) = 3^o a + c`, with `o` and `c` functions of `b`. Whether a comparison edge has met by
tick `t` is a function of `b`; whether its upper end is late is a function of the landing point.
Hence

    P(loss)  <=  P(edge not met by t) * sup over classes c of  d(c),

where `d(c)` is the late density on the class `c` modulo `3^o` at the landing level (classes
with the same `o` are compared; the budget is reduced by `o`). The pair estimate in its
progression form, applied at the landing level with the bits of `a`, shows that these `d(c)`
agree up to `C sqrt(t / (K - t))`: an **additive** error. With `t = K/(ln K)^4` the two factors
are `(ln K)^2 / sqrt(K)` and `mean + (ln K)^-2`, which mirrors the handoff's remark on wide
windows, and the product is again `1/sqrt(i)`. To gain the factor one needs `sup d(c) <= C * (mean of d)`, a **multiplicative**
statement: the late set must not be over-represented, by more than a constant, on the classes
modulo `3^o` reached by unmet edges. No estimate on pairs gives this, because pairs only
bound the measure of a boundary by `C / sqrt(K)`, never by a multiple of the measure of the
set it bounds. A weaker form, with `C` replaced by a constant times `K^2`, is true for a reason
that has nothing to do with pairs: `notes/first-passage.md`, Lemma 3.

---

## 5. What would have to be proved instead

The data are consistent with the following picture (**heuristic**), which locates the open
step precisely.

*Independence at exhaustion.* For `n` uniform among `K`-bit starts the first `K` ticks are
exactly random and bring the trajectory to `y = T^K(n)` with about `0.79 K` bits. After that no
randomness of `n` is left. The band average is small exactly when, for the landing points `y`
of unmet edges, lateness of `y` at its own level is not more likely than for a typical point.
§3.3 says this holds: being split is independent of where `r` lies. Proving it requires knowing
how the landing distribution sits relative to the late set of a lower level.

*Relation to known results.* Terras and Everett: almost every `n` has an iterate below `n`.
Korec: below `n^c` for every `c > log 3 / log 4 = 0.7925`, which is the landing height above.
Tao: almost every orbit (logarithmic density) attains almost bounded values; his proof controls
the first-passage distribution modulo powers of 3 with an error that is small only when the
final scale is large, which is why it stops short of 1. (The first two quoted from memory;
Tao's paper has since been read, and `notes/window-mixing.md` builds on it.) The
recursion "late at level `K`" ⊂ "atypical first phase" ∪ "landing in the late set of level
`0.79 K`" has depth `ln K / ln(1/0.79) ~ 4.2 ln K`. If the landing law is compared with the
uniform law stage by stage, a constant factor is lost at each stage and a power of `K` overall.
`notes/first-passage.md` avoids the compounding: the first-passage law from the top block to
*any* lower level has density at most about `O^2/2` with respect to uniform, `O` being the
number of odd steps allowed, so the loss is `K^2` once. Since the exceptional set of each
stage is thin by a power of its height, this is enough down to height `K^44`, and not below.

*What the windows add.* Local constancy converts the question about a set into a question
about window masses: it would suffice that no window of length `h` at the landing level
receives more than `(1 + eta)` times its share of landing points. The identity
`T^t(n) = (3^o / 2^t) n + (a term of order one for typical parity words)` reduces this to the
distribution, in intervals of
length about `2^(0.2075 t) L`, of the starts with exactly `o` odd steps in `t` ticks. That is a
concrete combinatorial question about parity words, and it is the place where the windows of
this method could interact with the first-passage literature.

**Measured** (`bin/landing`). For random intervals of that length the count of starts with
exactly `t/2` odd steps, divided by its expectation, has standard deviation

| `h` | 1 | 4 | 16 | 64 |
|---|---|---|---|---|
| `t` = 40 | 0.84 | 0.58 | 0.35 | 0.17 |
| `t` = 64 | 0.74 | 0.57 | 0.35 | 0.20 |

that is about `1.5 / sqrt(h)`, with no visible dependence on `t`; the largest ratio seen among
150 intervals at `h` = 64 was 1.68. Window masses are therefore even in mean square, at a rate
polynomial in the window length. The averaged form of this is close to the fine-scale mixing
of Syracuse offsets in Tao's proof (his Proposition 1.14, quoted from memory: the distribution
modulo `3^n` is, in `L^1`, nearly a function of the residue modulo `3^m`, so a run of `3^m`
consecutive residues carries nearly its share). Two things remain out of reach. The uniform
form fails for special intervals: just above `2^100`, where the starts have long runs of zero
bits and the first 64 parities are those of small numbers, the same ratio has mean 1.16
instead of 1. And even a uniform bound on window masses leaves the cost of the windows that
are split, which the pair estimate bounds by `C sqrt(log h / K)` and not by a multiple of the
late fraction. The pointwise bound of `notes/first-passage.md` replaces both: it needs no
window and no pair, and it bounds the landing mass of *every* set by a multiple of its size.

*A consequence for the plan.* With the product bound (Lemma 3 there), a loss in Section 4 has
probability at most `(pair estimate) x K^2 x (late density at the landing level)`. The missing
estimate would follow from a late density below `K^-2 (ln K)^-2` at lower levels with slightly
reduced budgets. In descent form ("hit" = "has come below `Z`") that is a theorem for
`Z >= K^90`. For the tree of 1 it is not: the late density at a level is bounded only through
heights at which `2^(-0.05 l) K^2` is small, and the verified range `2^71` is far below them.
So the band estimate carries no weight of its own, and the obstacle it was meant to remove
sits at the bottom of the recursion.

---

## 6. Recommendations

1. Stop trying to improve the band average by longer windows, a narrower band, a sharper pair
   estimate, or cancellation inside a window. Each was tested: §3.4, §3.1, Theorem 1, §3.2.
2. Treat any proposed proof of the missing estimate with the mirror test: run the same argument
   for `3n - 1` with true fates. If it goes through, it is wrong (§3.5). `bin/win -1` and
   `src/analyze_neg.py` make this a five-minute check for numerical claims.
3. Use first passage instead of bands. `notes/first-passage.md` proves the landing statement
   of §4.4 with a polylogarithmic loss, and from it that almost all `n` come below
   `(log n)^p` for every `p > 9.9911...`. The note has been through an independent check; the
   result itself is in a 2026 preprint (`notes/literature-2026.md`).
4. Read the 2026 preprints before any further work on the handoff's plan: the one with the
   same descent theorem, the one on positive lower density of predecessors (its constants and
   the scope of its formal verification), and the arXiv paper on coalescence of pairs, which
   is the handoff's pair estimate. They are not reachable from this environment.
5. Restate the goal. If predecessors of every `a` not divisible by 3 have positive lower
   density, as claimed, then density one for the tree of 1 is the conjecture. The targets that
   are not the conjecture are explicit: a positive density with a constant, a rate for the
   descent, and the height from which a bound has content. For the elementary method the last
   is computed exactly here: about `2^500` for 1000-bit starts, never near `2^71`
   (`src/descent_bound2.py K 0`).
6. For windows use Corollary 13 instead of band averages: a window of length `L` at height
   `x` is, up to `o(L)` of its starts, a mixture over at most `(log L)^{10.5}` funnel points
   at height `x/L`. The hit counts of `D`, `2D`, `3D` are then weighted sums over these points
   and the classes `(o, t)`; what the reduction does not give is `r` at the funnel points
   themselves. `src/funnel.py` shows the structure on exact data.
7. If the elementary line is continued, the remaining factor is `sqrt(K)`, the number of
   odd-step counts compatible with a landing point, and the second moment of the landing law
   (measured 3.03). `notes/first-passage.md` explains why neither yields to counting: the
   second moment of predecessor counts is exactly critical (`1/4 + 3/4 = 1`), and both need
   equidistribution of ticks beyond the `K` binary digits of the start, which in Tao's proof
   comes from 3-adic mixing. A sufficient condition is now stated (Proposition 16 and
   Corollary 17 there), and it is a statement about pairs, the handoff's own kind with the
   inequality reversed: *two random members of a window of length `2^k` reach the floor of
   the window after the same number of ticks and odd steps with probability at most
   `C/k^alpha`.* Four times out of five such a pair has met. With this hypothesis the exponent
   `9.99` becomes `(1/2 - alpha)/0.05`, and for `alpha = 1/2` the height `(log n)^{9.99}`
   becomes `(log log n)^{9.99}`. It is not proved. Measured on random windows up to `k = 30`
   the probability is about `0.12/sqrt(k)` (`src/subwindow.py`, `src/floor.c`); on windows
   ending at a power of two it shows no decay up to `k = 16`. In the first `k` ticks the
   parities of two members are independent and the statement holds at a fixed tick; the
   floor is reached after about `4.8 k`.
8. Do not expect density one for the tree of 1 from any of this. Every bound has the form
   (power of `K`) x `Z^(-0.05)` at height `Z`, and with `Z = 2^71` that exceeds 1.
9. For the band average and the hit counts use `notes/window-mixing.md`. The hit fraction
   of a dyadic block at budget `R` is `d_1 Phi((R - h/delta)/sqrt(2h/delta^3)) + o(1)`
   (Corollary 34), so the shape that Section 4 of the handoff tries to control is known and
   the whole question is the number `d_1`. Theorem 32 says that `d_1` is determined, up to
   `C_A B^{1-A}`, by the tree of 1 below `2^B`, where every integer is known to belong to it
   for `B = 71`. Making that effective means computing the constants of Proposition 7.3 of
   Tao's paper, which are not explicit, and beating the slow oscillations of §2.4. That is
   the concrete form of "density one" that this work leaves open; whether those constants
   can be brought anywhere near `B = 71` is not known, and nothing here suggests it.
10. The mirror test of item 2 applies to item 9 as well: the mean-value relation and the
   existence of densities are expected for `3n - 1` too (measured in §2.4), and there the
   density of the tree of 1 is 0.327. So no argument of this kind can give `d_1 = 1`
   without an input from small numbers.

---

## 7. Inputs that could not be verified

* **The cited drafts.** The handoff links about 25 `.md` files (`adaptive-three-counts.md`,
  `signed-block-count.md`, `synchronized.md`, `landing-bound.md`, ...). None is in this
  repository. Steps 2 to 5 of Section 6 were therefore read but not checked.
* **Tao's Proposition 7.3.** `notes/window-mixing.md` uses it as stated in the paper. Its
  proof (Sections 7.2 to 7.4 of the paper) was read but not re-derived, by me or by the
  reviewers.
* **Positive lower density of predecessors.** Step 6 is Mazur's predecessor theorem (2026
  preprint, not refereed; `notes/literature-2026.md`). It has since been read in full, with
  the earlier paper of his from which its analytic input comes, and every step of the
  qualitative statements has been checked here (December 2026; the computations in
  `src/check_mazur_section3.py`), with no error found. An independent review re-derived the
  same steps with its own exact checks and found no fatal error; its one gap (the
  uniformity of the predecessor paper's Appendix A.2) has the repair already recorded here,
  and its minor points are applied. They rest on Tao's Proposition 1.14,
  which is published; its proof (through Proposition 7.3) was read, not re-derived. Not
  checked: the explicit constants of the earlier paper, and the Lean formalizations, which
  were not compiled. The strongest bound of this kind in the refereed literature is
  Krasikov and Lagarias, at least `x^0.84` predecessors below `x`. The mirror map shows that
  such a result cannot by itself separate the trees: there every tree has positive
  density.

---

## 8. Reproducing

    make                                  # builds bin/pair, bin/win, bin/chain
    python3 src/check_handoff.py          # exact checks (about two minutes)
    python3 src/check_win.py              # engine against a direct Python computation
    bin/chain 65536 400000 1              # pair chain, sqrt(t) * P(not met)
    src/run_grid.sh GRID 200000           # window data for both maps (hours of CPU)
    python3 src/summarize.py GRID results # tables in results/
    python3 src/flux_law.py GRID/p_16384_64.txt
