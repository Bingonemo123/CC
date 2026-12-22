# The constant in Mazur's predecessor theorem, and the square norm of Tao's Syracuse density

December 2026; the computations are in `src/syrac_density.py`. Reviewed independently (an
exact rational recomputation for `k <= 6` included): no error; one unstated step (the
martingale property in Proposition D) is now written out, and twelve minor points, among them
Proposition F (the reviewer's suggestion), have been applied.

Step 6 of the handoff is Mazur's predecessor theorem (*Positive lower density of Collatz
predecessors*, 2026; `notes/literature-2026.md`): for every `a > 0` with `3 ∤ a`,
`#{x < Y : x reaches a} >= c_a Y` for large `Y`, with `c_a = 3/(256 R 3^m)` and
`m = 132 R C_* + 1` (its (4.3), (4.6)). The seed `R` reaches `a`, lies in a fixed residue
class `y` modulo `3^q`, and must have no positive return (`S^t(R) != R` for `t >= 1`).
Mazur's Remark 4.3 says that `R` is chosen existentially, so the constant is not effective
and gives no bound in terms of `a`. Here:

* the seed can be taken from two explicit candidates (which of the two is not decided), so
  `R <= K_0 a` for a constant `K_0` (Lemma A);
* then `log(1/c_a)` is at most a constant times `a^{1/A}`, for every `A` (Proposition B); this
  rate needs only Lemma A and the freedom in the exponent `A` of the mixing bound;
* the step that costs most is the bound on the largest value of `rho_m` (`(2/3) 3^m` in the
  predecessor paper, `(2/3) 2^m` by (8.9) of the log-time paper). With the square norm in its
  place the constant is polynomial in `a` if `<rho_m^2>` grows at most polynomially in `m`
  (Proposition E), and with an `L^p` norm, `1 < p < 2`, it is `a^{-p/(p-1)}` if the limit
  density is in `L^p` (Proposition F). The measurements are consistent with linear growth of
  `<rho_m^2>` and with a finite `L^{1.5}` norm;
* `<rho_k^2>` satisfies an exact recursion (Lemma C). It shows that the limit density of
  Tao's Syracuse random variable is not square integrable, although it is positive almost
  everywhere on the units (Proposition D).

None of this bears on whether the conjecture holds. It changes Step 6 only in its constant.
Throughout, `S` is the Syracuse map on odd numbers and `<f>_k` is the mean of a function `f`
on `Z/3^k`. Following both of Mazur's papers, `mu_k` is the law of
`Y_k = 2^{-A_k}(3 Y_{k-1} + 1) mod 3^k` (with `Y_0 = 0` and independent `P(A = a) = 2^{-a}`),
`rho_k = (2/3) 3^k mu_k`, and `Psi_j(z) = 4^j z + (4^j - 1)/3`. The law of `Y_k` is the law of
Tao's `Syrac(Z/3^k Z)` (the same sum with the geometric variables relabelled).

## Lemma A (an explicit seed)

Let `a > 0` with `3 ∤ a`. Let `e` be 1 or 2 with `2^e a ≡ 1 (mod 3)`, and let
`R_k = (2^{e+2k} a - 1)/3`. Then for `k >= 1`, `S(R_k) = u`, the odd part of `a`, and at most
one `k >= 1` has `R_k` periodic under `S`. Consequently, for every `q`, every class `y`
modulo `3^q` and every `k_1 >= 1`, one of the two indices `k` in `[k_1, k_1 + 2 * 3^q)` with
`R_k ≡ y (mod 3^q)` gives a seed with no positive return, and that seed is at most
`4^{k_1 + 2 * 3^q} a`.

*Proof.* `3 R_k + 1 = 2^{e+2k} a`, so `S(R_k) = u`. If `R_k` is periodic, so is `u`, and `R_k`
lies on the cycle of `u`. `S` permutes that cycle, so `R_k` is the only point of the cycle that
`S` maps to `u`. Two periodic `R_k` would be two such points. By Mazur's Lemma 2.3 (lifting the
exponent), `R_k mod 3^q` depends only on `k mod 3^q` and takes every value once in a period, so
the class `y` contains exactly two indices of the interval. The bound is
`R_k < 2^{e+2k} a/3 < 4^{k+1} a` with `k < k_1 + 2 * 3^q`. ∎

This replaces Mazur's Lemma 2.1, the only step that needs to know whether `u` is
periodic; the other properties of the seed that his proof uses (`R >= B_0`, `R ≡ y mod 3^q`,
`R` reaches `a`, no positive return) hold, and Proposition 3.1 needs no upper bound on `R`.
With `k_1` the least index with `R_{k_1} >= B_0`, where `B_0 = 16^b`, one has `k_1 <= 2b + 1`,
so the seed is at most `K_0 a` with `K_0 = 4^{2b + 1 + 2 * 3^q}`. `K_0` depends on the
constants `B_0`, `q` of Proposition 3.1 of the predecessor paper and not on `a`. They are
explicit if the recipe of Section 8 of the log-time paper is (its Section 8.1 is proved only in
its Lean development, and its explicit majorants after (8.7) were not checked here).

## Proposition B (the dependence on `a`)

Let `A >= 1`, and let `C_A` be a constant with `<|rho_k - rho_m o pi_{k,m}|>_k <= C_A m^{-A}`
for `1 <= m <= k`. This is (2.3) of the log-time paper, which is Tao's Proposition 1.14; it
holds for every `A`. Lemma 8.1 of the log-time paper gives `A = 6` with an explicit constant
`C` for the laws, so `C_6 = 2C/3` here (`rho = (2/3) 3^k mu`). Let `R` be a
seed as in Lemma A, and let `m >= 1` with `m^A >= 132 R C_A`. Then the predecessor theorem
holds with

    c_a  >=  1 / (16896 R^2 <rho_m^2>_m)  >=  1 / (7510 R^2 (5/3)^m).

So `log(1/c_a) <= (132 K_0 C_A a)^{1/A} log(5/3) + 2 log a + O_A(1)`. For every `eps > 0`,
`c_a >= exp(-a^eps)` for all large `a`; with the explicit `A = 6`, `c_a >= exp(-K a^{1/6})`
with an explicit `K` (given Section 8).

*Proof.* Take the data of Proposition 3.1 of the predecessor paper for `X`: words `w` in `W`,
distinct sources `x_w` in `[X, 32X)` (its Lemma 4.1, since `R` has no positive return),
`3^k <= X`, `k >= m`, weights `0 <= v_w <= omega(w) <= R/x_w`, and

    2/3  <=  sum_w v_w f(x_w),        f = sum_{j <= J} 4^{-j} rho_k o Psi_j.

Write `rho_k = rho_m o pi + delta`. The part with `delta` is at most `44 R <|delta|>_k`, by
Mazur's own argument (each `Psi_j` permutes `Z/3^k`, and a class modulo `3^k` contains at most
`33 X/3^k` integers of `[X, 32X)`). By the choice of `m`, this is at most `1/3`. For the rest,
let `g = sum_j 4^{-j} rho_m o pi o Psi_j`. Minkowski's inequality gives
`<g^2>_k^{1/2} <= (4/3) <rho_m^2>_m^{1/2}`, and Cauchy–Schwarz gives

    sum_w v_w g(x_w)  <=  (sum_w v_w^2)^{1/2} (sum_w g(x_w)^2)^{1/2}
                      <=  ((R/X) U)^{1/2} (33 X <g^2>_k)^{1/2},        U = sum_w v_w.

So `1/3 <= (4/3)(33 R U <rho_m^2>_m)^{1/2}`, that is `U >= 1/(528 R <rho_m^2>_m)`. As in
Mazur's proof, `#{x < Y : x reaches a} >= X U/R` with `X = Y/32`. The second bound is
Lemma C. ∎

Mazur's own bound replaces `<rho_m^2>` by `max rho_m <= (2/3) 3^m` and gives
`c_a = 3/(256 R 3^m)`; with (8.9) of the log-time paper, `max rho_m <= (2/3) 2^m` (each step
multiplies the largest atom by at most `2/3`), the same argument gives `3/(256 R 2^m)`. His
choice `m = 132 R C_* + 1` (with `A = 2`) is larger than needed and makes the constant
`exp(-O(a))`. The least `m` with `m^2 >= 132 R C_*` already gives `exp(-O(a^{1/2}))`, with
either bound, and the least `m` with `m^A >= 132 R C_A` gives `exp(-O(a^{1/A}))` with the
largest-value bound as well: the rate comes from Lemma A and the exponent `A` alone.
Cauchy–Schwarz changes only the base, `5/3` in place of 2, at the cost of `R^2` in place of
`R`; it matters for Propositions E and F.

## Lemma C (the square norm)

For `k >= 1`, with `G_j(n) = <rho_n * (rho_n o Psi_j)>_n`,

    <rho_k^2>_k  =  <rho_{k-1}^2>_{k-1}  +  2 sum_{j >= 1} 4^{-j} G_j(k-1),

and `G_j(n) <= <rho_n^2>_n`. Hence `<rho_k^2>_k <= (5/3) <rho_{k-1}^2>_{k-1}` and
`<rho_k^2>_k <= (4/9)(5/3)^k`.

*Proof.* `Y_k` has the law of `2^{-A}(1 + 3Z) mod 3^k`, with `Z ~ mu_{k-1}` independent of
`A`. Take two independent copies `(A, Z)` and `(A', Z')`. Modulo 3 the two values agree
exactly when `A ≡ A' (mod 2)`. If `A - A' = 2j` with `j >= 0`, they agree modulo `3^k` exactly
when `1 + 3Z ≡ 4^j (1 + 3Z')`, that is, when `Z ≡ Psi_j(Z') (mod 3^{k-1})`. Negative `j` is
the same with the roles exchanged, and `P(A - A' = 2j) = 4^{-|j|}/3`. With
`<rho_n^2>_n = (4/9) 3^n sum_y mu_n(y)^2` and
`P(Z ≡ Psi_j(Z')) = (9/4) 3^{-n} G_j(n)`, this is the identity. The term `j = 0` is the
diagonal: the two copies take the same valuation, with probability `1/3`, which the factor
`3` of one more digit exactly compensates. The bound on `G_j` is Cauchy–Schwarz, since
`Psi_j` permutes `Z/3^n`. Finally `2 sum_j 4^{-j} = 2/3` and `<rho_0^2> = 4/9`. ∎

## Proposition D (the limit density is positive on the units and not square integrable)

Regard `rho_k` as a function on the 3-adic integers `Z_3`, constant on the classes modulo
`3^k`. By (2.3) (Tao's Proposition 1.14) the `rho_k` form a Cauchy sequence in `L^1(Z_3)`, so
they converge in `L^1` to a limit `rho_inf`. Moreover `Y_k mod 3^{k-1}` is
`2^{-A_k}(3 (Y_{k-1} mod 3^{k-2}) + 1) mod 3^{k-1}`, so by induction its law is `mu_{k-1}`:
the `rho_k` form a martingale for the classes modulo `3^k`, `E[rho_k | 3^{k-1}] = rho_{k-1}`.
Since conditional expectation is continuous in `L^1`,
`E[rho_inf | 3^m] = lim_k E[rho_k | 3^m] = rho_m`: `rho_m` is the conditional expectation of
`rho_inf` on the classes modulo `3^m` (and `rho_k -> rho_inf` almost everywhere, by the
martingale convergence theorem). Then:

(a) `rho_inf > 0` almost everywhere on the units `Z_3^*`;

(b) `liminf_n G_1(n) >= int rho_inf (rho_inf o Psi_1) > 0`; hence `<rho_k^2>_k >= c k` for
some `c > 0` and all large `k`, and `rho_inf` is not in `L^2(Z_3)`.

*Proof.* (a) Let `(L g)(y) = 3 sum 2^{-a} g(psi_a(y))`, summed over the `a >= 1` with
`2^a y ≡ 1 (mod 3)`, where `psi_a(y) = (2^a y - 1)/3`; on `3 Z_3` put `L g = 0`. The proof of
Lemma C (one step of the recursion) says `rho_k = L rho_{k-1}`. `psi_a` maps the class
`{2^a y ≡ 1}` onto `Z_3` and multiplies Haar measure by 3, so `||L g||_1 <= ||g||_1`, and
`rho_inf = L rho_inf`. Let `Z` be the zero set of `rho_inf`, `c` a unit class, and `a_0` an
exponent with `2^{a_0} ≡ c^{-1}`. For almost every `y` in `Z ∩ c`, every term of the sum
vanishes, so `psi_a(y)` is in `Z` for every `a ≡ a_0 (mod 2)`. Since
`psi_{a+2}(y) = 4 psi_a(y) + 1 = Psi_1(psi_a(y))`, the set `Z' = psi_{a_0}(Z ∩ c)` satisfies
`Psi_1^j(Z') ⊂ Z` (up to null sets) for every `j >= 0`. Under `z -> 3z + 1`, `Psi_1` becomes
multiplication by 4 on `1 + 3 Z_3`, a rotation by a topological generator of that compact
group; it is ergodic. So `B = union_{j >= 0} Psi_1^j(Z')` has `Psi_1(B) ⊂ B` and the same
measure, hence is invariant, and has measure 0 or 1. If `Z ∩ c` had positive measure, so would
`Z'` (three times as much); then `B` and `Z` would have full measure. That contradicts
`int rho_inf = 2/3`.

(b) Take a subsequence along which `G_1(n)` tends to its `liminf` and, after thinning,
`rho_n -> rho_inf` almost everywhere. `Psi_1` preserves measure, so `rho_n o Psi_1` converges
too. Fatou's lemma gives the inequality. On the class `z ≡ 1`, `Psi_1(z) = 4z + 1 ≡ 2` is a
unit, so by (a) the integrand is positive almost everywhere there. In Lemma C every term is
nonnegative, so `<rho_k^2>` increases by at least `G_1(k-1)/2` at each step. If `rho_inf`
were in `L^2`, the conditional expectations `rho_k` would have `<rho_k^2> <= ||rho_inf||_2^2`,
by Jensen's inequality. ∎

(b) is a statement about Tao's random variables alone. I have not seen it stated. It says that
the fine-scale mixing of Tao's Proposition 1.14 holds in `L^1` but not in `L^2`: by the
martingale property, `<|rho_k - rho_m o pi|^2> = <rho_k^2> - <rho_m^2>`, which for fixed `m`
tends to infinity as `k` grows. The increments come from the terms `j >= 1` of Lemma C, two
copies whose valuations differ by `2j`; the diagonal `j = 0` only carries `<rho_{k-1}^2>`
forward. The largest values of `rho_k` sit at `-1`, the fixed point of `y -> (1 + 3y)/2` (the
cycle `-1 -> -1` of `3x + 1`), where `rho_k(-1)` is about `0.975 (3/2)^k`; that single atom
contributes about `0.95 (3/4)^k` to `<rho_k^2>`, which tends to 0. But the growth is
concentrated around `-1` at every scale: measured, the ball `-1 + 3^i Z_3` carries about
`(16/15)(3/4)^i` of the increment (exactly `4/5` for `i = 1`; then 0.60, 0.45, 0.34), against
0.20, 0.047, ... for the balls `1 + 3^i Z_3`.

## Proposition E (conditional: a polynomial constant)

If `<rho_m^2>_m <= C m^B` for all `m`, then Proposition B gives
`c_a >= c_{A,B} a^{-2 - B/A}`, for every `A`. With `B = 1`, the predecessor theorem would hold
with `c_a >= a^{-2-eps}` up to a constant depending on `eps`. On average the densities are at
least of order `1/a`: by Corollary 55 (a) of `notes/window-mixing.md`, the densities `d(P(a))`
of the odd `a` in `[y, 2y)` add up to at least `1/delta = 2.409` in the limit (that their
average is also at most of order `1/a` is the open upper half of the octave law).

*Proof.* Take `m` the least integer with `m^A >= 132 R C_A`, so
`m <= (132 K_0 C_A a)^{1/A} + 1`, and use `R <= K_0 a`. ∎

The hypothesis is not proved. By Lemma C it follows from a bound
`G_j(n) <= C' n^{B-1}` for the cross-correlations (a bound on `<rho^2>` controls only the
partial sums of `kappa_n`). `G_j(n)` is `(4/9) 3^n` times the probability
that two independent Syracuse variables satisfy `Z ≡ Psi_j(Z') (mod 3^n)`, a collision off the
diagonal. Cauchy–Schwarz gives back only `<rho_n^2>`, and Tao's decay of the characteristic
function (polynomial in the level) does not suffice either.

## Proposition F (conditional: the constant from an `L^p` norm)

Let `1 < p < 2` and `p' = p/(p - 1)`. With `R` and `m` as in Proposition B,

    c_a  >=  (33/32) (132 R ||rho_m||_p)^{-p'},        ||rho_m||_p = <rho_m^p>_m^{1/p}.

If `rho_inf` is in `L^p(Z_3)`, then `||rho_m||_p <= ||rho_inf||_p` for every `m`, and
`c_a >= c_p a^{-p/(p-1)}` with `c_p = (33/32)(132 K_0 ||rho_inf||_p)^{-p'}`, with no hypothesis on
growth: for example `c_a >> a^{-3}` if `rho_inf` is in `L^{1.5}`. As `p -> 2` the exponent
tends to `-2`; at `p = 2` the formula is Proposition B, and Proposition D says that `p = 2` is
excluded.

*Proof.* As for Proposition B, with Hölder's inequality in place of Cauchy–Schwarz. Since
`v_w <= R/X`, `sum_w v_w^{p'} <= (R/X)^{p'-1} U`; a class modulo `3^k` contains at most
`33 X/3^k` sources, so `sum_w g(x_w)^p <= 33 X <g^p>_k`; Minkowski's inequality gives
`<g^p>_k^{1/p} <= (4/3) ||rho_m||_p`. As `(p' - 1)/p' = 1/p`,

    1/3  <=  (R/X)^{1/p} U^{1/p'} (33 X)^{1/p} (4/3) ||rho_m||_p  =  (33 R)^{1/p} U^{1/p'} (4/3) ||rho_m||_p,

so `U >= 4^{-p'} (33 R)^{-(p'-1)} ||rho_m||_p^{-p'}`, and `c_a >= U/(32 R)` gives the bound.
The second statement is Jensen's inequality for the conditional expectation `rho_m` of
`rho_inf` (Proposition D). ∎

This was suggested by the independent review. Whether `rho_inf` is in some `L^p`, `p > 1`, is
not known; the operator `L` of Proposition D expands the `L^p` norm by at most
`((1 + 2^p)/3)^{1/p}` per level by Minkowski's inequality, which is more than 1 for `p > 1`,
so a proof would need the cancellations that Lemma C shows for `p = 2`.

## Measurements (`src/syrac_density.py`)

Exact laws modulo `3^k` in floating point. The recursion of Lemma C holds to `7e-16`.

| `k` | `<rho^1.5>` | `<rho^2>` | `<rho^2.5>` | `rho(-1)/(3/2)^k` | `G_1` | `G_3` | `kappa_k` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.695 | 0.741 | 0.805 | 0.889 | 0.296 | 0.741 | 0.2116 |
| 5 | 0.939 | 1.571 | 2.983 | 0.964 | 0.316 | 0.569 | 0.2072 |
| 9 | 1.077 | 2.399 | 7.067 | 0.972 | 0.320 | 0.550 | 0.2077 |
| 13 | 1.171 | 3.232 | 14.046 | 0.974 | 0.323 | 0.550 | 0.2090 |
| 15 | 1.207 | 3.650 | 19.071 | 0.975 | | | |

`kappa_k = 2 sum_j 4^{-j} G_j(k)` is the increment of `<rho^2>`. It is `0.2116`, `0.2051`,
`0.2063` for `k = 1, 2, 3`, and from `k = 6` it rises steadily, from `0.2069` to `0.2090`
(`k = 13`) and `0.2097` (`k = 16`, in the review's run), by steps that shrink by a factor of
about 0.9; if they keep doing so, `kappa_k` tends to about `0.212`. This is consistent with
linear growth of `<rho_k^2>` (`B = 1`), but it does not prove it. `G_1` still rises by about
`0.0006` per level at `k = 13`, by smaller steps each time. The increments of `<rho^{1.5}>`
shrink by a ratio that rises from `0.903` (`k = 9`) to `0.925` (`k = 16`); extrapolated, the
limit is about 1.42 to 1.46. At `k = 16` the ratios of successive increments of `<rho^p>` are
`0.902`, `0.925`, `0.957`, `0.982` for `p = 1.25`, `1.5`, `1.75`, `1.9` (the review's run): all
below 1 but still rising, so a finite `L^p` norm for `p < 2` is consistent with the data,
weakly so near `p = 2`. The largest value of `rho_k` is `rho_k(-1)` at every level computed.
These are measurements up to `k = 16`, not bounds.

## What changes elsewhere

* The remark "Nothing decides between (i) and (ii)" under Corollary 7 of `notes/pair-chain.md`
  says that `c_a` and `X_a` are not effective. With Lemma A, `c_a` is bounded below
  explicitly as a function of `a`, given the explicit constants of the log-time paper's
  Section 8 (its Lemma 8.1 is proved only in Lean, and its majorants after (8.7) were not
  checked here). The bound is useless all the same: in that corollary `a` is a point of a
  hypothetical orbit that does not reach 1, so `a > 2^71`, and the bound is below
  `exp(-a^{1/6})` (since `R > a`). The true `c_a` may be much larger. `X_a` is not made
  explicit here.
* Mazur's theorem enters the structural picture of `README.md` (Collatz is equivalent to no
  unbounded orbit and no second cycle) only through `c_a > 0`, so that picture does not change.
