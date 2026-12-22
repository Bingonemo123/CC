# First passage: a pointwise landing bound, and descent to polylogarithmic height

`notes/findings.md` ends at one obstacle: the pair estimate controls the set of late starts
only *additively*, and the missing estimate needs *multiplicative* control of where a
trajectory lands (a rare set at a lower level must be hit rarely). This note proves such a
landing bound by counting and draws the consequences.

## Status

**Proved here.** Lemmas 1 to 4, 7 and 11, Theorems 5, 8 and 12, Corollaries 2, 6, 9, 10 and 13,
Lemma 14, Propositions 15 and 16. Corollary 17 is conditional on a hypothesis about pairs of
starts that is stated there and not proved.
The finite parts are checked exhaustively on small blocks and windows
(`src/check_handoff.py`, N5 to N13).
A second, independent pass re-derived every step and re-tested every finite statement with
its own code; it found no error in Theorem 5 or Corollary 6, and its corrections (constants,
wording, omitted details in the proof of Corollary 6, the range in which the statements have
content) are incorporated. Lemma 7, Theorem 8 and Corollaries 9 and 10 were written after that
pass and went through a second independent pass of the same kind (238 configurations of
levels and windows by enumeration, an independent evaluator for the table): no error in
Lemma 7, Theorem 8 or Corollaries 9 and 10; its corrections (a misprinted digit, the count of
odd-step values used by the script but not stated in the theorem, two gaps in the proof of
Corollary 10, an ill-posed sentence about "a bound below 1") are incorporated. Theorem 8
cannot be tested non-trivially by enumeration: at sizes that can be enumerated its right side
exceeds the block. What is tested there is each step of its proof. The short-window statements
(Lemma 11, Theorem 12, Corollary 13 and the remarks) went through a third independent pass:
line by line, and by enumeration with its own code (about 45000 configurations of `X`, levels
and `w_i` for `h` from 2 to 16, including every valid level sequence for `h <= 8`, and
sampled starts at `h = 300` and `h = 1000`). It found no error in Lemma 11, Theorem 12 or
Corollary 13 and no counterexample; it found one wrong pair of numbers in Remark 5 and
several imprecise sentences, all corrected. The same limit applies as for Theorem 8: at
sizes that can be enumerated the right side of Theorem 12(i) exceeds the window, so
enumeration tests the steps of the proof and not the final inequality where it has content.
Propositions 15 and 16 and Corollary 17 were written after that pass. A fourth independent
pass (own code, about 40 million enumerated instances, `h` from 3 to 16) covered them: no
error in the three statements; it corrected the wording of the hypothesis and of the
remarks, and it found that windows ending at a power of two behave differently from random
ones, which is now reported there.

**Superseded in part.** `notes/window-mixing.md` (December 2026) takes the 3-adic mixing
estimate of Tao's paper as an input and proves the descent statement of Corollary 13 with
any slowly growing height in place of `(log H)^p`, in every window. What this note keeps is
that it is elementary and explicit: its theorems have computable constants
(`src/descent_bound2.py`), the ones there do not. The hypothesis `P(alpha)` of Corollary 17
is still open; that note makes it unnecessary for the descent statement.

**Not new.** A literature search in December 2026 (search-engine summaries only: the papers
themselves are not reachable from this environment) shows that the main statement is in
preprints of 2026. See `notes/literature-2026.md` for the list and the links. In short:

- I. A. Shaik, *Polylogarithmic descent for almost all Collatz orbits in natural density*
  (preprint, 2026): almost every `n`, in natural density, has an iterate below
  `(log n)^A f(n)` for every `f` tending to infinity, with `A = 9.9911...`, and a rate for
  every larger exponent. The summary describes the method as parity-vector counting and
  first-passage analysis. The exponent is `1/(2 c(1))` in the notation below, the same
  critical exponent as Corollary 9, so the mechanism is presumably the same.
- Preprints of Allikvere, of Mazur, and of Luo, Kolpakov and al-Jammas (2026) state the
  stronger conclusion: an iterate below any threshold tending to infinity, in natural density.
  That is Tao's theorem with natural density in place of logarithmic density, and it needs
  3-adic mixing, which nothing in this note provides.

None of these was read and none is known to me to be refereed. What this note adds is a short
self-contained derivation with machine checks of every finite step, a precise account of
where the method stops, and the form for short windows (Corollary 13), which I did not see
in any of the summaries; whether it is in one of the papers I cannot tell. The note says
nothing about reaching 1.

## Setting

`T(n) = n/2` for even `n` and `(3n+1)/2` for odd `n`. A *tick* is one application of `T`, an
*odd step* a tick applied to an odd number. `B(k)` is the block `{n : 2^k <= n < 2^(k+1)}`.

For a real `Y >= 2` and an integer `n >= Y`, let `t = tau_Y(n)` be the least `s >= 1` with
`T^s(n) < Y` (infinite if there is none), `Pass_Y(n) = T^t(n)` the first-passage value, and
`o_Y(n)` the number of odd steps among the first `t` ticks.

## Lemma 1 (tree size)

Let `n >= Y`, `t = tau_Y(n)` finite, `o = o_Y(n)`, `y = Pass_Y(n)`. Then `Y/2 <= y < Y` and

    0  <=  y - 3^o n / 2^t  <=  (o/2) (y/Y).

*Proof.* Write `x_s = T^s(n)` and `e_s` for the parity of `x_s`, so
`x_{s+1} = (3^{e_s} x_s + e_s)/2`. With `M_s = prod_{s <= r < t} 3^{e_r}/2` (so `M_t = 1`,
`M_0 = 3^o/2^t`), unfolding gives

    y = x_t = M_0 n + sum over odd steps s of (1/2) M_{s+1},

and, because every correction is nonnegative, `x_t >= M_s x_s` for all `s`. The last tick is a
halving: an odd step increases the value, and `x_{t-1} >= Y > x_t`. Hence `y >= Y/2`, and
every odd step `s` has `s + 1 <= t - 1`, so `x_{s+1} >= Y` and
`M_{s+1} <= x_t / x_{s+1} <= y/Y`. Summing over the `o` odd steps gives the claim. ∎

(After an odd step from `x_s >= Y` the value is above `3Y/2`, so the lemma holds with `o/3`
in place of `o/2`. The weaker form is kept because every check uses it.)

## Corollary 2 (pointwise landing bound)

Let `X >= Y >= 2`, let `y` be an integer in `[Y/2, Y)` and `0 <= o <= Y`. The number of
integers `n` in `[X, 2X)` with `Pass_Y(n) = y` and `o_Y(n) = o` is at most

    2 ( o X / (Y - o/2) + 1 ).

Consequently, for `0 <= O <= Y` and any set `E` of integers in `[Y/2, Y)`,

    #{ n in [X, 2X) : Pass_Y(n) in E, o_Y(n) <= O }  <=  |E| ( O(O+1) X / (Y - O/2) + 2(O+1) ).

*Proof.* Fix also `t`. By Lemma 1, `n` lies in the interval
`[ y (1 - o/(2Y)) 2^t/3^o , y 2^t/3^o ]`, of length `(o/2)(y/Y) 2^t/3^o`; here `o <= Y` makes
`1 - o/(2Y) >= 1/2`. If the interval meets `[X, 2X)` then
`2^t/3^o < 2X / (y (1 - o/(2Y)))`, so its length is at most `o X/(Y - o/2)` and it contains at
most `o X/(Y - o/2) + 1` integers. For given `o` the same inequalities put `2^t` in
`[3^o X/y, 4 * 3^o X/y)`, which contains at most two powers of two. Sum over `o <= O`. ∎

A uniform choice in `[Y/2, Y)` has weight `2/Y` per point, and `X` starts are distributed over
`Y/2` values. So: **the law of the first-passage value of a uniform start in `[X, 2X)`,
restricted to trajectories with at most `O` odd steps, has density at most about `O^2/2` with
respect to the uniform law on `[Y/2, Y)`**, whatever the ratio `X/Y`. This is an upper bound
only; the law is far from uniform (see Measurements).

## Lemma 3 (product form)

Let `U` be a set of residues modulo `2^s`. In the setting of Corollary 2,

    #{ n in [X, 2X) : n mod 2^s in U, Pass_Y(n) in E, o_Y(n) <= O }
        <=  |E| |U| ( O(O+1) X / ((Y - O/2) 2^s) + 4(O+1) ).

In particular, if `X` is a multiple of `2^s` and `2^s Y <= X`, an event determined by the first
`s` parities and an event determined by the first-passage value satisfy
`Pr(both, o_Y <= O) <= (O+1)(O+4)/(1 - O/(2Y)) * Pr(U) * |E|/Y`.

*Proof.* The same intervals: among `L + 1` consecutive integers at most `|U| (L/2^s + 2)` have
their residue in `U` (in fact `L/2^s + 1`). ∎

## Lemma 4 (descent inside one block; Terras, Everett, Korec)

Let `l >= 1` and `k` with `l < 2^k`. The number of `y` in `B(l)` such that `T^s(y) >= 2^k` for
all `s <= l` is at most

    #{ words in {0,1}^l with more than (k - 2)/log2(3) ones }.

*Proof.* The first `l` parities of `y` determine `y mod 2^l` and conversely, so they run over
all words exactly once as `y` runs over `B(l)`. Let `a_s` be the number of ones among the
first `s` and `P_s = 3^{a_s}/2^s`. If `a_l <= (k-2)/log2(3)` then `P_l <= 2^{k-l-2}`; let `s`
be the first index with `P_s <= 2^{k-l-2}`. For `0 < r <= s` the factor `P_s/P_r` is at most
1, so as in Lemma 1, `x_s <= P_s y + s/2 < 2^{k-l-2} 2^{l+1} + l/2 < 2^k`. ∎

By Chernoff's bound, with `k = ceil(theta l) + 2` and `log4(3) < theta < 1` the count is at
most `2^{l (1 - c)}`, where

    c = c(theta) = 1 - H2( theta / log2(3) )  >  0,

`H2` being the binary entropy in bits. `c(0.9) = 0.0133`, `c(0.99) = 0.0453`, and `c` tends to
`c(1) = 0.050044` as `theta` tends to 1.

## Theorem 5 (descent through stages)

Fix `theta` in `(log4(3), 1)` and `c = c(theta)`. For an integer `K` put `l_0 = K` and
`l_{j+1} = ceil(theta l_j) + 1`. Let `m >= 1` be such that `l_0 > l_1 > ... > l_m`, and let
`O = l_0 + ... + l_{m-1}`. If `O <= 2^{l_{m-1}}`, then

    #{ n in B(K) : T^s(n) >= 2^{l_m + 1} for all s >= 0 }
        <=  2^{K(1-c)}  +  sum_{j=1}^{m-1} 2^{l_j (1-c)} ( O(O+1) 2^K / (2^{l_j + 1} - O/2) + 2(O+1) ).

*Proof.* Put `Y_j = 2^{l_j + 1}`, so that a first passage below `Y_j` lands in `B(l_j)`. Let
`F_j` be the set of `y` in `B(l_j)` with `T^s(y) >= Y_{j+1}` for all `s <= l_j`. By Lemma 4
with `k = l_{j+1} + 1 = ceil(theta l_j) + 2`, `|F_j| <= 2^{l_j (1-c)}`.

Take `n` in `B(K)` outside `F_0`. It passes below `Y_1` within `l_0` ticks, at some
`y_1` in `B(l_1)`. Since `l_2 + 1 <= l_1`, `y_1 >= Y_2`, so the first passage of `n` below
`Y_2` is the first passage of `y_1` below `Y_2`; if `y_1` is outside `F_1` this happens within
a further `l_1` ticks. Continuing, either the trajectory of `n` goes below `Y_m`, or there is
a least `j` in `1..m-1` with `Pass_{Y_j}(n)` in `F_j`, and then `n` has reached `Y_j` in at
most `l_0 + ... + l_{j-1} <= O` ticks, in particular with at most `O` odd steps. For each `j`
the number of such `n` is bounded by Corollary 2 with `X = 2^K`, `Y = Y_j`, `E = F_j`. ∎

The point of the argument is that Corollary 2 is applied **from the top block to every lower
level directly**. The loss `O^2` is paid once, not once per stage, and the set `F_j` it is
applied to has density `2^{-c l_j}`, a power of the height.

## Corollary 6

For `theta` as above there is a constant `C` such that for all `K >= 1` and all real `Z >= 2`

    #{ n in B(K) : T^s(n) >= Z for all s >= 0 }  <=  C K^2 Z^{-c(theta)} 2^K.

Hence for every `p > 2/c(1) = 39.96` there is `A > 0` such that all but `O(x / (log x)^A)` of
the integers `n <= x` have an iterate below `(log2 n)^p`. (With `theta = 0.99` and `p = 45`,
any `A <= 0.0379`.)

*Proof.* Write `c = c(theta)` and `L = 2/(1 - theta)`. If `Z >= 2^{K+1}` the set is empty
(`s = 0`), and if `K^2 Z^{-c} >= 1` the claim holds with `C = 1`; so let
`K^{2/c} < Z < 2^{K+1}`. For `K` below any fixed `K_0` this forces `Z^{-c} >= 2^{-c(K_0+1)}`,
which is absorbed in `C`; so let `K >= K_0`, hence `Z` large.

*Levels.* `l_{j+1} < theta l_j + 2`, so `l_j <= theta^j K + L`, and `l_{j+1} < l_j` as long as
`l_j >= L`. Let `m` be least with `2^{l_m + 1} <= Z`. Then `l_{m-1} > log2 Z - 1 > L`, so the
levels decrease strictly down to `l_m`, and `m <= log K / log(1/theta) + L + 1`. Therefore
`O <= K/(1 - theta) + m L <= 2K/(1 - theta)` for `K >= K_0`, and the hypothesis of Theorem 5
holds: `2^{l_{m-1}} > Z/2 > K^{2/c}/2 >= O`.

*The bound.* A trajectory that stays above `Z` stays above `2^{l_m+1}`. In Theorem 5,
`2^{K(1-c)} <= 2^c Z^{-c} 2^K`. Since `O/2 <= 2^{l_j}` and `l_j <= K - 1`, the `j`-th term is
at most `(O(O+1) + O + 1) 2^{-c l_j} 2^K`. The levels are distinct integers, so
`sum_j 2^{-c l_j} <= 2^{-c l_{m-1}}/(1 - 2^{-c}) < (Z/2)^{-c}/(1 - 2^{-c})`.

*Second statement.* Choose `theta` with `p c(theta) > 2`. For `n` in `B(K)`,
`(log2 n)^p >= K^p`; take `Z = K^p` and sum `K^{2 - p c} 2^K` over `K <= log2 x`. ∎

The statement is asymptotic, and the constant is large. Evaluating the right side of Theorem 5
with exact binomial tails (`theta = 0.99`) at the level nearest `K^p`, it drops below `2^K`
from about `K = 10^5` for `p = 60`, from about `K = 10^10` for `p = 50`, and only between
`K = 10^42` and `K = 10^50` for `p = 45`. At accessible sizes the bound says the following
(`src/descent_bound.py`): among the starts in `B(K)`, all but a fraction `2^-10` go below

| `K` | Theorem 5, `theta = 0.99` | Theorem 8 below | one block alone (Lemma 4), same fraction |
|---|---|---|---|
| 1000 | `2^798` | `2^716` | `2^873` |
| 1500 | `2^861` | `2^743` | `2^1286` |
| 10^4 | `2^1016` | `2^784` | `2^8173` |
| 10^5 | `2^1162` | `2^819` | `2^80027` |
| 10^6 | `2^1304` | `2^857` | `2^794939` |

For Theorem 5 a tenfold increase of `K` adds about 145 to the exponent, 44 per doubling of
`K`; for Theorem 8, from `K = 10^4` on, it adds about 36, 11 per doubling. The levels of the
third column are the greedy choice of the script, not optimal: an independent search found
`2^686` for `K = 1000` and `2^746` for `K = 10^4` at the same fraction.

## The loss can be reduced to about `sqrt(K)`

The factor `O^2` in Corollary 2 is the product of two things: the number of possible values
of `o`, and the width `o/2` of the correction in Lemma 1. Both are much smaller for starts
that have behaved typically in the earlier stages, and the untypical ones can be thrown away
at the level where they first become untypical, at the price already paid in Theorem 5.

Let `K = l_0 > l_1 > ... > l_m >= 1` be integers with `l_i < 2^{l_{i+1}+1}`, and
`w_0, ..., w_{m-1} >= 0` reals. Put `Y_j = 2^{l_j+1}`, `d_i = l_i - l_{i+1}`,
`g = 2 - log2(3) = 0.41504`, and

- `F_j`: the `y` in `B(l_j)` with `T^s(y) >= Y_{j+1}` for all `s <= l_j` (as in Theorem 5);
- `Bad_j`: the `y` in `B(l_j)` such that for some `1 <= s <= l_j` the number `a_s` of odd
  values among `y, T(y), ..., T^{s-1}(y)` has `|a_s - s/2| > w_j`;
- `omax_i = min( l_i, floor( (d_i + 2 + 2 w_i)/g ) )`;
- `Delta_j = sum_{i<j} (3 + 4 w_i)/g`;
- `kappa_j = (1/2) sum_{i<j} omax_i 2^{l_j - l_{i+1}}`.

Call `n` in `B(K)` *good up to stage `j`* if for every `i < j` the point
`y_i = Pass_{Y_i}(n)` (with `y_0 = n`) lies outside `F_i` and outside `Bad_i`.

## Lemma 7 (stage bookkeeping)

Let `n` be good up to stage `j >= 1`, `y = y_j = Pass_{Y_j}(n)`, `t = tau_{Y_j}(n)`,
`o = o_{Y_j}(n)`, and let `o_i` be the number of odd steps between the passages below `Y_i`
and `Y_{i+1}`. Then

(a) `(d_i - 1 - 2 w_i)/g < o_i < (d_i + 2 + 2 w_i)/g` for every `i < j`; so `o` lies in an open
    interval of length `Delta_j` that does not depend on `n`, and takes at most `D_j + 1`
    values, where `D_j = min( Delta_j, l_0 + ... + l_{j-1} )`;

(b) `0 <= y - 3^o n / 2^t <= kappa_j (y / Y_j)`;

(c) if `kappa_j <= Y_j/2`: for given `y` in `B(l_j)` and `o`, the number of `n` in `B(K)` that
    are good up to stage `j` with `Pass_{Y_j}(n) = y` and `o_{Y_j}(n) = o` is at most
    `2 ( 2 kappa_j 2^K / (Y_j - kappa_j) + 1 )`;

(d) `|F_j|` is at most the number of words of length `l_j` with more than
    `(l_{j+1} - 1)/log2(3)` ones, and `|Bad_j|` is at most four times the number of words of
    length `l_j` with more than `l_j/2 + w_j` ones.

*Proof.* (a) Stage `i` starts at `y_i >= 2^{l_i} >= Y_{i+1}` and, `y_i` being outside `F_i`,
ends after `tau_i <= l_i` ticks at `y_{i+1}` in `B(l_{i+1})`. Lemma 1 for this stage gives
`0 <= y_{i+1} - 3^{o_i} y_i / 2^{tau_i} <= (o_i/2)(y_{i+1}/Y_{i+1})`, and
`o_i <= l_i <= Y_{i+1}`, so `3^{o_i}/2^{tau_i}` lies between `y_{i+1}/(2 y_i)` and
`y_{i+1}/y_i`, hence strictly between `2^{-d_i-2}` and `2^{-d_i+1}`:

    d_i - 1  <  tau_i - o_i log2(3)  <  d_i + 2.

`y_i` is outside `Bad_i` and `o_i = a_{tau_i}` with `tau_i <= l_i`, so
`|o_i - tau_i/2| <= w_i`. Eliminating `tau_i` from the two relations gives the bounds on
`o_i`. Summing, `o = o_0 + ... + o_{j-1}` lies in an open interval of length `Delta_j`. Also
`0 <= o <= tau_0 + ... + tau_{j-1} <= l_0 + ... + l_{j-1}`.

(b) As in Lemma 1, `y - 3^o n/2^t` is the sum over the odd steps `s` of `(1/2) M_{s+1}` with
`M_{s+1} <= y / x_{s+1}`. An odd step of stage `i` is not the last tick of that stage, so
`x_{s+1} >= Y_{i+1}`. There are `o_i <= omax_i` of them by (a). Hence the sum is at most
`(y/2) sum_i omax_i / Y_{i+1} = kappa_j y / Y_j`.

(c) The proof of Corollary 2 with `kappa_j` in place of `o/2`: for given `t`, `n` lies in an
interval of length `kappa_j (y/Y_j) 2^t/3^o < 2 kappa_j 2^K/(Y_j - kappa_j)`, and at most two
values of `t` are possible because `kappa_j/Y_j <= 1/2`.

(d) The first is Lemma 4 with `k = l_{j+1} + 1`. For the second, the parities are a uniform
word, `S_s = 2 a_s - s` is a simple symmetric walk, and by the reflection principle
`Pr(max_{s <= l} S_s > 2w) <= 2 Pr(S_l > 2w)`; the same holds for the minimum. ∎

## Theorem 8 (descent through stages, refined)

With the notation above, if `kappa_j <= Y_j/2` for `1 <= j <= m-1`, then the number of `n` in
`B(K)` that are not good up to stage `m` is at most

    |F_0 u Bad_0|  +  sum_{j=1}^{m-1} |F_j u Bad_j| ( D_j + 1 ) 2 ( 2 kappa_j 2^K / (Y_j - kappa_j) + 1 ),

and every `n` that is good up to stage `m` goes below `Y_m`. In particular the display bounds
`#{ n in B(K) : T^s(n) >= Y_m for all s >= 0 }`.

*Proof.* A start that is good up to stage `m` goes below `Y_m`, as in Theorem 5. Any other
start has a least `j <= m-1` with `y_j` in `F_j u Bad_j`, and is good up to stage `j`. For
`j >= 1` there are at most `D_j + 1` values of `o` by Lemma 7(a) and, for each of them and
each `y` in `F_j u Bad_j`, at most `2(2 kappa_j 2^K/(Y_j - kappa_j) + 1)` starts by
Lemma 7(c). ∎

(For the bound on the starts that never go below `Y_m` alone, `Bad_{m-1}` is not needed: put
`w_{m-1}` infinite, which enters no `Delta_j` or `kappa_j` with `j <= m-1`.)

Relative to the mean `2^{K+1}/Y_j`, the loss at level `Y_j` is `2 kappa_j (D_j + 1)` in
place of `O(O+1)/2`. Here `kappa_j` is about `1.2 (d_{j-1} + 2 w_{j-1})`, a quantity of the
size of `l_j = log2 Y_j` (in Theorem 5 it was `O/2`, of the size of `K`), and `Delta_j` is
about `9.6 sum_i w_i`, of the size of `sqrt(K log K)` when `w_i` is a few standard deviations
`sqrt(l_i)/2` (in Theorem 5 it was `O`). For `K` around `10^3` and windows wide enough to be
useful, `Delta_j` is still larger than the number of ticks, `D_j` is the trivial count, and
the whole gain over Theorem 5 comes from `kappa_j` (about 250 against `O/2` of about 7000);
the count of odd-step values starts to help from `K` around `10^4`.

## Corollary 9

For `theta` in `(log4(3), 1)` there is a constant `C` such that for all `K >= 2` and all real
`Z >= 2`

    #{ n in B(K) : T^s(n) >= Z for all s >= 0 }  <=  C K^{1/2} (log(K Z))^{3/2} Z^{-c(theta)} 2^K.

Hence for every `p > 1/(2 c(1)) = 9.9911...` and every `q < p c(1) - 1/2`, all but
`O(x/(log x)^q)` of the integers `n <= x` have an iterate below `(log2 n)^p`.

*Proof.* As for Corollary 6 we may assume `Z < 2^{K+1}`, `K >= K_0` and `Z >= K^{1/(2c)}`.
Take the levels of Theorem 5, `m` least with `Y_m <= Z`, and `w_i = lambda sqrt(l_i)` with
`lambda^2 = (ln K + c ln Z)/2`. By Lemma 7(d) and the bounds of Chernoff and Hoeffding,
`|F_j| <= 2^{l_j(1-c)}` and `|Bad_j| <= 4 exp(-2 lambda^2) 2^{l_j} = 4 K^{-1} Z^{-c} 2^{l_j}`.
From `l_i <= theta^i K + L`: `sum_i sqrt(l_i) <= sqrt(K)/(1 - sqrt(theta)) + m sqrt(L)`, so
`Delta_j + 1 <= C_1 lambda sqrt(K)`. From `omax_i <= l_i`, `l_i <= theta^{-(j-i)} l_j` and
`l_{i+1} - l_j >= j - i - 1`: `kappa_j <= (l_j/2) sum_{d >= 0} theta^{-(d+1)} 2^{-d}
= l_j/(2 theta - 1)`, which is far below `Y_j/2`. So the right side of Theorem 8 is at most

    C_2 lambda sqrt(K) 2^K ( sum_j l_j 2^{-c l_j}  +  K^{-1} Z^{-c} sum_j l_j ).

The levels are distinct integers above `log2 Z - 1`, so the first sum is at most
`C_3 log2(Z) Z^{-c}`; the second is at most `2K/(1 - theta)`. With `lambda <= (ln(KZ))^{1/2}`
this is the claim. For the second statement choose `theta` with `p c(theta) - 1/2 > q`, take
`Z = K^p` and sum over the blocks below `x`. ∎

The exponent `1/(2 c(1))`, with `c(1) = 1 - H2(1/log2 3)`, is the critical exponent
`9.9911...` of Shaik's preprint, and `p c(1) - 1/2` is his rate. His abstract states more at
the critical exponent itself (`(log n)^A f(n)` with `A = 1/(2c(1))` and any `f` tending to
infinity); Corollary 9 stops short of that by the factor `(log)^{3/2}` and by `theta < 1`.

Evaluated with exact binomial tails and levels chosen stage by stage
(`src/descent_bound2.py`), Theorem 8 gives the third column of the table above.

Because the exceptional set comes with a rate, the statement passes to sparse sets of starts.
If a set `A` of positive integers has at least `x/(log x)^a` elements up to `x` for all large
`x`, then for every `p > (a + 1/2)/c(1)` all but a vanishing proportion of the elements of `A`
have an iterate below `(log2 n)^p`: the exceptional set up to `x` has `O(x/(log x)^q)`
elements with `q > a`. For the primes (`a = 1`) any `p >= 30` will do.

## Corollary 10 (the descent takes the expected time)

Let `gamma = g/2 = 1 - log2(3)/2 = 0.2075`, the mean loss of height in bits per tick. For
every `eps > 0` there is `C(eps)` such that for all `n <= x` outside a set of size `o(x)`,
with `Z = (log2 n)^{C(eps)}`:

    tau_Z(n)  =  (1/gamma + O(eps)) log2 n,        o_Z(n)  =  (1/(2 gamma) + O(eps)) log2 n.

That is, the trajectory needs `4.82 log2 n` ticks, `2.41 log2 n` of them odd steps, to come
down to polylogarithmic height, as the random model predicts.

*Proof.* Fix any `theta` in `(log4(3), 1)`, say `theta = 0.9`. Use Theorem 8 with the levels
of Theorem 5, `m` least with `Y_m <= K^C`, and `w_i = eps (1 - theta) l_i / 2`. Then
`|Bad_j| <= 4 exp(-eps^2 (1-theta)^2 l_j / 2) 2^{l_j}`, again a power of the height, and
the loss `2 kappa_j (D_j + 1)` is at most a power of `K`; so the number of starts in `B(K)`
that are not good up to stage `m` is `o(2^K)` when `C = C(eps)` is large (of order
`eps^{-2} (1 - theta)^{-2}`). For a good start, Lemma 7(a) and `2 w_i <= eps (d_i + 2)` give
`o_i = (d_i/g)(1 + O(eps)) + O(1)` and `tau_i = o_i log2(3) + d_i + O(1)`. Summing over the
`O(log K)` stages, the passage below `Y_m` has `o = (K/g)(1 + O(eps))` and
`tau = (2K/g)(1 + O(eps))` once `log K <= eps K`.

It remains to pass from `Y_m` to `Z = (log2 n)^C`, which lies in `[K^C, (K+1)^C)`. For large
`K` this is inside `[Y_m, 2 Y_{m-1})`, hence inside `[Y_m, Y_{m-2}]`. The passage times and odd
counts are monotone in the threshold, so `tau_Z` and `o_Z` lie between their values at
`Y_{m-2}` and at `Y_m`, which differ by at most `l_{m-2} + l_{m-1} = O(log K)`. ∎

## Short windows

Nothing above needs the starts to fill a block. Take the `H = 2^h` consecutive integers of a
window `[X, X + H)`, anywhere. The count goes through with `h` in the role of `K`, and it
says that the `h` binary digits in which the starts differ buy a descent by the factor `H`,
after which almost the whole window is travelling through a few hundred or thousand integers.

Let `h >= 1`, `H = 2^h`, `X >= H` an integer and `U = X/H`. Let
`h = b_0 > b_1 > ... > b_m >= 0` be integers with `b_i < 2^{b_{i+1}+1}`, and
`w_0, ..., w_{m-1} >= 0` reals. Put `Y_j = U 2^{b_j+1}` (so `Y_0 = 2X`), `d_i = b_i - b_{i+1}`,
and define `omax_i`, `Delta_j`, `kappa_j` as before with `b` in place of `l`:
`omax_i = min(b_i, floor((d_i + 2 + 2w_i)/g))`, `Delta_j = sum_{i<j} (3 + 4w_i)/g`,
`kappa_j = (1/2) sum_{i<j} omax_i 2^{b_j - b_{i+1}}`. Put `rho_j = kappa_j / Y_j`.

For a word `e_1 ... e_b` of zeros and ones write `a_s = e_1 + ... + e_s`. Call it *slow* (for
`b, d`) if `3^{a_s} > 2^{s-d-1}` for all `1 <= s <= b`, and *bad* (for `b, w`) if
`|a_s - s/2| > w` for some `1 <= s <= b`. `V_j` is the set of words of length `b_j` that are
slow for `(b_j, d_j)` or bad for `(b_j, w_j)`. The *word* of an integer `y` at stage `j` is the
sequence of parities of `y, T(y), ..., T^{b_j - 1}(y)`; it depends only on `y mod 2^{b_j}`,
and every word belongs to exactly one residue.

Call `n` in `[X, X + H)` *good up to stage `j`* if for every `i < j` the word of
`y_i = Pass_{Y_i}(n)` (with `y_0 = n`) is outside `V_i`.

## Lemma 11 (window bookkeeping)

Let `n` in `[X, X + H)` be good up to stage `j >= 1`, and let `y`, `t`, `o`, `o_i` be as in
Lemma 7. Then

(a) `y_i` lies in `[Y_i/2, Y_i)` for `i <= j`, stage `i` takes at most `b_i` ticks, `o_i`
    satisfies the inequalities of Lemma 7(a), and `o` takes at most `D_j + 1` values, where
    `D_j = min( Delta_j, b_0 + ... + b_{j-1} )`;

(b) `0 <= y - 3^o n / 2^t <= kappa_j (y / Y_j)`;

(c) if `rho_j <= 1/2`: for given `y`, `o`, `t` there are at most
    `kappa_j 2^{h - b_j} / (1 - rho_j) + 1` such `n`, and for given `o` at most three values of
    `t` occur;

(d) if `rho_j <= 1/2`: for given `o` and `t`, the landing points `y` lie in an interval of
    length less than `(2^{b_j + 1} + kappa_j) / (1 - rho_j)`;

(e) `|V_j|` is at most the number of words of length `b_j` with more than
    `(b_{j+1} - 1)/log2(3)` ones, plus four times the number with more than `b_j/2 + w_j`
    ones.

*Proof.* (a) `y_0 = n` lies in `[X, X + H)`, inside `[Y_0/2, Y_0)` because `H <= X`. Let
`y_i` be in `[Y_i/2, Y_i)` with a word that is not slow, and let `s <= b_i` be the first index
with `P_s = 3^{a_s}/2^s <= 2^{-d_i - 1}`. As in Lemma 4,
`T^s(y_i) <= P_s y_i + s/2 < Y_{i+1}/2 + b_i/2 <= Y_{i+1}`, because
`b_i < 2^{b_{i+1}+1} <= Y_{i+1}`. So the trajectory of `y_i` goes below `Y_{i+1}` within `b_i`
ticks. Since `Y_{i+1} <= Y_i/2 <= y_i`, this is the first passage of `n` below `Y_{i+1}`,
and `y_{i+1}` lies in `[Y_{i+1}/2, Y_{i+1})` by Lemma 1. The rest is the proof of Lemma 7(a),
which uses only these two inclusions, `tau_i <= b_i <= Y_{i+1}`, and that the word of `y_i` is
not bad.

(b) The proof of Lemma 7(b); note `Y_j / Y_{i+1} = 2^{b_j - b_{i+1}}`.

(c) Put `R = 2^t y / 3^o`. By (b), `R (1 - rho_j) <= n <= R`, and `X <= n < 2X` gives
`X <= R < 2X/(1 - rho_j)`. The interval `[R(1 - rho_j), R]` has length
`R rho_j < 2X rho_j/(1 - rho_j) = kappa_j 2^{h - b_j}/(1 - rho_j)`. For the values of `t`:
`y` is in `[Y_j/2, Y_j)` and `R` in `[X, 4X)`, so `2^t = 3^o R / y` lies in the open interval
from `3^o X/Y_j` to `8 * 3^o X/Y_j`, which contains at most three powers of two.

(d) With `A = 3^o/2^t`, (b) reads `A n <= y <= A n/(1 - rho_j)`, and `X <= n <= X + H - 1`.
So `y` lies in `[A X, A (X + H)/(1 - rho_j))`, of length `A (H + rho_j X)/(1 - rho_j)`. Since
`A X <= y < Y_j`, `A H < Y_j H / X = 2^{b_j + 1}` and `A rho_j X < rho_j Y_j = kappa_j`.

(e) A slow word has `3^{a_b} > 2^{b - d - 1}` at `b = b_j`, `d = d_j`, that is, more than
`(b_{j+1} - 1)/log2(3)` ones. The bad words are counted as in Lemma 7(d). ∎

## Theorem 12 (descent from a window)

With the notation above, suppose `rho_j <= 1/2` for `1 <= j <= m` (part (i) needs this only
for `j <= m - 1`).

(i) The number of `n` in `[X, X + H)` that are not good up to stage `m` is at most

    |V_0|  +  sum_{j=1}^{m-1} 3 (D_j + 1) |V_j| ( (2 + kappa_j 2^{-b_j})/(1 - rho_j) + 1 ) ( kappa_j 2^{h - b_j}/(1 - rho_j) + 1 ).

(ii) Every `n` that is good up to stage `m` goes below `Y_m = (X/H) 2^{b_m + 1}`. Its
first-passage value lies in `[Y_m/2, Y_m)` and in one of at most `3 (D_m + 1)` intervals,
each of length less than `(2^{b_m + 1} + kappa_m)/(1 - rho_m)`, and its number of odd steps up
to that passage lies in a fixed interval of length `Delta_m`. The intervals depend only on
`X`, `h`, the levels and the `w_i`: they are the intervals `[A X, A (X + H)/(1 - rho_m))`,
`A = 3^o/2^t`, for the integers `o` of the interval of Lemma 11(a) and the integers `t` with
`3^o X/Y_m < 2^t < 8 * 3^o X/Y_m`, whether or not a start realizes the pair.

*Proof.* (i) A start that is not good up to stage `m` has a least `j <= m - 1` such that the
word of `y_j` is in `V_j`, and is good up to stage `j`. For `j = 0`: the `H` consecutive
integers run through every residue modulo `2^h` once, so `|V_0|` starts are concerned. For
`j >= 1` there are at most `3(D_j + 1)` pairs `(o, t)` by Lemma 11(a),(c). For each pair
the landing points lie in an interval of some length `L < (2^{b_j+1} + kappa_j)/(1 - rho_j)`
by (d); an interval of length `L` contains at most `L/2^{b_j} + 1` integers of each residue
class modulo `2^{b_j}`, hence at most `|V_j| (L/2^{b_j} + 1)` integers whose word is in `V_j`.
Each of them is the landing point of at most `kappa_j 2^{h-b_j}/(1 - rho_j) + 1` starts with
this `(o, t)`, by (c).

(ii) Lemma 11(a), (c) and (d) with `j = m`; for the pairs `(o, t)` listed, `A < Y_m/X`, which
is all that the length bound in (d) uses. ∎

For `X = H = 2^K` this is Theorem 8 with worse constants (there the landing points fill
`B(l_j)` and can be counted exactly); at `K = 1000` the difference is 43 binary digits of
height, `2^759` against `2^716`. As after Theorem 8: for the statement that a start goes below
`Y_m` the words of `V_{m-1}` that are bad but not slow need not be excluded.

## Corollary 13

For `theta` in `(log4(3), 1)` there is a constant `C` such that for all `h >= 2`, `H = 2^h`,
all integers `X >= H` and all real `Z >= 2`

    #{ n in [X, X + H) : T^s(n) >= (X/H) Z for all s >= 0 }  <=  C h^{1/2} (log(h Z))^{3/2} Z^{-c(theta)} H.

Hence, for every `p > 1/(2 c(1)) = 9.9911...`, as `H` tends to infinity and uniformly in
`X >= H`: all but `o(H)` of the integers in `[X, X + H)`

- have an iterate below `(X/H) (log2 H)^p`,
- reach it after `(log2 H)/g + O( sqrt(log H loglog H) )` odd steps, `1/g = 2.41`,
- and pass on the way through one of at most `C' (log H)^{p + 1/2} (loglog H)^{1/2}` integers,
  which are determined by `X`, `H` and the choice of `p` and `theta`.

*Proof.* As for Corollary 9, with `h` and `b_j` in the roles of `K` and `l_j`:
`b_{j+1} = ceil(theta b_j) + 1`, `m` least with `2^{b_m + 1} <= Z`,
`w_i = lambda sqrt(b_i)`, `lambda^2 = (ln h + c ln Z)/2`, and we may assume
`h^{1/(2c)} <= Z < 2^{h+1}` and `h >= h_0`. Then all `b_j` with `j <= m` exceed
`theta (log2 Z - 1)`, `kappa_j <= b_j/(2 theta - 1) <= 2^{b_j} <= Y_j/2`, and the two brackets
in Theorem 12(i) are at most `7` and `3 kappa_j 2^{h - b_j}`. By Lemma 11(e),
`|V_j| <= (2^{-c b_j} + 4 h^{-1} Z^{-c}) 2^{b_j}`. So the number of starts that are not good up
to stage `m` is at most `C_2 lambda sqrt(h) 2^h ( sum_j b_j 2^{-c b_j} + h^{-1} Z^{-c} sum_j b_j )`,
which is bounded as before. Good starts go below `Y_m <= (X/H) Z`.

For the three statements take `Z = h^p` with `p c(theta) > 1/2`. The second is Lemma 11(a)
summed over the stages: the number `o` of odd steps up to the passage below `Y_m` differs
from `(h - b_m)/g` by at most `(2m + 2 sum_i w_i)/g = O(lambda sqrt(h))`, and
`lambda^2 = O(log h)`. The first iterate below `(X/H) h^p` comes no later than that passage
and after the passage below `Y_{m-1}`, so its odd-step count differs from `o` by at most
`b_{m-1} = O(log h)`. The third is
Theorem 12(ii): `3(D_m + 1) = O(lambda sqrt(h))` intervals of length less than
`2 (2^{b_m+1} + kappa_m) <= 2Z + O(log Z)`. ∎

Remarks.

1. *General length.* For `4 <= H <= X` not a power of two, cover `[X, X + H)` by the two
   windows of length `2^h`, `h = floor(log2 H)`, at its two ends. The corollary holds with
   `4X/H` in place of `X/H` (`3X/H` would do) and `2C` in place of `C`.

   *How large `H` must be.* The exponent `9.9911...` is a limit. The proof takes
   `b_{j+1} = ceil(theta b_j) + 1`, which decreases only while `b_j >= 2/(1 - theta)`, and
   `p c(theta) > 1/2` forces `theta` close to 1: for `p = 10.5` the proof gives nothing before
   `h = 2^38`, for `p = 10` nothing before `h = 2^2194` (for `p = 12`: `h = 2^9`; for `p = 20`:
   from the start, up to the constant). What the theorem gives for windows of
   a size one can write down is in Remark 5.

2. *What is new compared with a full block.* `X` may be as large as one likes. For
   `H = X^beta` the statement is: almost all `n` in `[X, X + X^beta)` have an iterate below
   `X^{1 - beta} (log X)^p`. The parities alone (Lemma 4) give `X^{1 - 0.2075 beta + eps}`: they
   use each of the `h` free digits once, while here every free digit is worth one binary
   digit of descent, which takes `1/gamma = 4.82` ticks.

3. *Why it stops at `X/H`.* Below `Y_m` the starts of the window are no longer distinguishable
   by anything the argument can see: they sit on polylogarithmically many integers. On
   exact data, at sizes far below those where the bounds have content (`H = 2^16`, first
   passage below `(X/H) 2^7`), 65536 consecutive starts land on
   about 3400 integers in 120 to 135 intervals of length at most 127, for 40-bit, 60-bit,
   100-bit and 300-bit `X` alike; 90% of the starts land on about 1700 of them. From there on the fate of the
   window is the fate of these integers, about which the method says nothing.

4. *For the handoff.* Its windows `D = [x, x + L)` are of this kind. For all but `o(L)`
   members of `D`,

       r(n)  =  o(n) + r(y(n)),

   where `y(n)` is one of at most `(log L)^{p + 1/2 + eps}` integers near `(x/L)(log L)^p`
   determined by the window, and `o(n)` lies within `O(sqrt(log L loglog L))` of `2.41 log2 L`.
   So the odd-step counts of a window, and with them the hit counts `C_R(D)` for every budget
   `R`, are determined up to `o(L)` by the map `n -> (o(n), y(n))` and by polylogarithmically
   many values of `r` at height `x/L`,
   and the three windows `D`, `2D`, `3D` of the handoff come down to the same height `x/L`.
   This is exact bookkeeping, not an estimate of `r`: it moves the question from `L` starts at
   height `x` to `(log L)^{10.5}` integers at height `x/L`, and no further. The count
   `(log L)^{10.5}` is asymptotic (see Remark 1); for `L = 2^{100000}` the proved funnel is at
   height `2^862 (x/L)`, and for the windows of the handoff's data (`L` up to 4096) the
   theorem says nothing and the funnel is an observation (Remark 6).

5. *Explicit values.* Theorem 12(i) evaluated with exact binomial tails
   (`src/descent_bound2.py h -10 --window`; the worst case `X = H` is used for `rho_j`): of
   any `2^h` consecutive integers `n >= 2^h`, all but a fraction `2^-10` have an iterate below
   `n / 2^a`, with

   | `h` | `a`, Theorem 12 | `a`, parities alone (Lemma 4) |
   |---|---|---|
   | 1000 | 241 | 127 |
   | 10^4 | 9170 | 1827 |
   | 10^5 | 99138 | 19973 |

   For large windows nearly every free digit is converted into descent; the remainder (759,
   830 and 862 digits here) is the height `(log H)^p` with its constants. For small windows
   the theorem gives nothing beyond Lemma 4: with the exceptional fraction at one half, several
   stages beat a single one from about `h = 650` (`a = 132` both ways at `h = 650`, `171`
   against `143` at `h = 700`, `422` against `205` at `h = 1000`).

6. *Two phases, measured* (`src/coalesce.py 300 18 7`: the `2^18` integers following a random
   300-bit `X`, each followed to its first value below `X/2^d`):

   | depth `d` | distinct values | values carrying 90% of the starts | two random starts on the same value |
   |---|---|---|---|
   | 9 | 13708 | 6714 | 0.0002 |
   | 12 | 2912 | 1106 | 0.0012 |
   | 15 | 555 | 177 | 0.008 |
   | 18 | 140 | 42 | 0.045 |
   | 26 | 46 | 12 | 0.11 |
   | 50 | 19 | 6 | 0.19 |
   | 82 | 14 | 5 | 0.32 |
   | 260 | 6 | 3 | 0.40 |

   Down to depth `h = 18` the number of values falls by a factor of four to five for every
   three digits of descent. This is the phase that Corollary 13 describes for large windows;
   it covers depths up to `h - p log2 h`, which is empty for `h = 18`, so the table shows the
   mechanism and is not an instance of the corollary. Below `h` the remaining hundred or so
   values keep merging, slowly: this second phase is the subject of the handoff's pair
   estimate. The deep rows are those of one window and vary strongly from window to window:
   on three other random 300-bit windows the rows down to depth 50 are the same within 10%,
   while the probability in the last row is 0.37, 0.57 and 0.88. In every row the two starts on a common value have also made
   the same number of odd steps: a window that is short compared with its height can only
   merge synchronously, because `3^a/2^b` cannot be that close to 1.

## How this compares

| | height reached by almost all `n` | density | tools |
|---|---|---|---|
| Terras 1976 | `n` | natural | parity vectors |
| Allouche 1979 | `n^0.869` | natural | parity vectors |
| Korec 1994 | `n^theta`, `theta > log4(3) = 0.7925` | natural | parity vectors |
| Tao 2019 | any `f(n)` tending to infinity | logarithmic | 3-adic mixing of Syracuse variables |
| Shaik 2026 (preprint) | `(log n)^{9.9911} f(n)`; rate above that exponent | natural | parity vectors, first passage |
| Allikvere; Mazur; Luo, Kolpakov, al-Jammas 2026 (preprints) | any `f(n)` tending to infinity | natural | 3-adic mixing, uniform in a block |
| Corollary 6 | `(log n)^p`, `p > 39.96` | natural, with a rate | parity vectors and Corollary 2 |
| Corollary 9 | `(log n)^p`, `p > 9.9911...` | natural, with a rate | the same and Lemma 7 |
| Corollary 13 | `(X/H) (log H)^p` for almost all `n` in any window `[X, X + H)` | uniform in `X >= H` | the same and Lemma 11 |

The first four rows are as summarized by the search results and my memory; the 2026 rows are
from abstracts as summarized by a search engine, unread and unrefereed as far as I know.
Tao's introduction (as summarized) names the obstacle to iterating Korec's result: the
uniform measure has no invariance under the map, so the iteration "may send almost all of
`[1, x]` into a very sparse subset of `[1, x^theta]`". Corollary 2 is the elementary answer:
the image cannot be sparser than a factor `O^2`, and the exceptional sets are thin by a power.
The method cannot reach Tao's conclusion: at height `Z` the bound is a power of `K = log2 n`
times `Z^{-c}`.

## Measurements

`bin/passage K kY` follows every start in `B(K)` to its first passage below `2^kY`. With
`N(y)` the number of starts landing on `y` and mean `2X/Y`:

| `kY` (with `X/Y = 2^8`) | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| `max N(y)` / mean | 7.7 | 10.8 | 14.8 | 13.0 | 17.6 | 21.0 | 20.9 |
| mean of `N(y)`/mean under the landing law | 2.80 | 3.01 | 2.97 | 2.95 | 3.02 | 3.03 | 3.03 |
| 99% of the landing mass has `N(y)`/mean below | 7.8 | 10.9 | 12.4 | 10.0 | 11.1 | 11.4 | 11.5 |

The same `y` gives the same ratio for other values of `X/Y` (`y = 901`: 10.84 at `2^8`, 10.80
at `2^10`, 10.74 at `2^17`). The landing law is far from uniform (a third of the points,
the multiples of 3, receive one start each; half of the mass sits on points with more than
2.4 times the mean), but:

- the largest density is about `log2 Y`, far below the proved bounds, and does not depend on
  where the trajectories start;
- the second moment settles: between 2.80 and 3.03, and 3.02 to 3.03 at the three largest
  sizes.

The exceptional sets of Lemma 4 are hit in proportion to their size: landing probability
divided by density is 0.98 to 1.02 in the cases of `passage` and N8 (sets of density 0.2 to
0.4); the independent pass found 0.97 to 1.07 for thinner sets (density 0.04 to 0.17).

**What a proof of either observation would give.** If the second moment were bounded
uniformly, `sum_y N(y)^2 <= C0 (2X/Y) X` for all `X >= Y`, then by Cauchy's inequality
`Pr(Pass_Y(n) in E) <= sqrt(C0 |E| / (Y/2))`, the power of `K` in Corollaries 6 and 9
disappears, and

    Pr( the trajectory of n never goes below Z )  <=  C Z^{-c/2}   uniformly in n.

That is the statement "almost all orbits attain almost bounded values" in natural density
with a power rate. The second moment counts pairs of starts in `[X, 2X)` with the same first
passage, so the open statement is: two independent starts coalesce above height `Y` with
probability `O(1/Y)`.

## Lemma 14 (merge identity for the second moment)

Let `X >= Y` be integers and suppose every start in `[X, 2X)` has a first passage below `Y`.
Call the values `n, T(n), ...` before the first passage the *path* of `n`. Let `A(w)` be the
number of starts whose path contains `w`, and `R` the number of pairs `(n, s)` with `s >= 1`
and `T^s(n)` on the path of `n` and in `[X, 2X)`. Then

    sum_y N(y)^2  =  X + 2R + 2 sum over z = 2 mod 3 of A(2z) A((2z-1)/3).

*Proof.* Count ordered pairs of starts with the same first passage `y`. Equal starts give
`X`, pairs on one path give `2R`. Otherwise neither start is on the path of the other. Both
paths end with `2y` (a first passage is entered by a halving), so they have a first common
value `z`, which is not a start of the pair; the two paths enter `z` from different
predecessors, which are `2z` and `(2z-1)/3`. Conversely a start through `2z` and a start
through `(2z-1)/3` first meet at `z`, because a path visits `z` at most once. ∎

Checked exactly (N9, and independently for 19 pairs `(X, Y)`). The merge term carries almost
everything: at `K = 16`, `Y = 2^10` the normalized second moment 3.018 splits as 2.952 from
merges and 0.066 from the first two terms (`R/X` is about 3.7 in the cases computed; it is
not bounded here by proof).

## Why the remaining factor is hard

**The factor `sqrt(K)`.** It is the number of odd-step counts compatible with a landing
point. For a given `y` the starts that can land on it with `o` odd steps fill an interval of
length about `(X/Y) log Y` around `y 2^t/3^o`, one interval for each `o` in a window of width
`sqrt(K)`, and Lemma 7 counts every integer in every interval. In truth only a fraction
`1/sqrt(K)` of the integers in the `o`-th interval make exactly `o` odd steps. Proving that is
a local limit theorem for `o_Y(n)` on short intervals, that is, equidistribution of ticks
beyond the `K` ticks that the binary digits of `n` supply. Interval counting cannot give it.
Proposition 16 and Corollary 17 below make this precise: a statement about pairs of starts
that would be sufficient, and what each power of it would give.

**The exponent `c`.** `2^{-c(1) l}` is, up to a power of `l`, the true proportion of `l`-bit
numbers that do not go below their own size within `l` ticks. To do better one has to follow
those numbers further, and after `l` ticks they form a set no larger than the exceptional set
of the next level, so counting gives nothing.

**The second moment is exactly critical.** Read backwards, a value `w` has the predecessor
`2w`, and also `(2w-1)/3` when `w = 2 mod 3`, one time in three. If `A(w)` behaves like
`phi X/w`, the two predecessors contribute `phi/2` and `3 phi/2`. For the `p`-th moment the
factor per generation is `2^{-p} + (1/3)(3/2)^p`, which is 1 for `p = 1` (conservation of
mass) and again for `p = 2`: `1/4 + 3/4 = 1`. So the squared density is conserved along the
tree and every branch point adds the cross term of Lemma 14 on top: without a barrier the
second moment of predecessor counts grows with the depth (in the model with independent
branching the limit has a tail `x^{-2}`). The first-passage barrier removes the branches that
dip below `Y`, and the cross terms of the octave `a` levels above `Y` enter with weight
`2^{-a}`; that is why the measured second moment converges (3.03) and the largest density is
only about `log2 Y`. It is also why Cauchy's inequality cannot close a recursion for the
second moment: there is no room, the diagonal part already has factor exactly 1.

**The two feeds of a branch point are negatively dependent.** For `z = 2 mod 3` let
`u = z A(2z)/X` and `v = z A((2z-1)/3)/X`. For `K = 20`, `Y = 2^8` and `z` in the octaves 1
to 9 above `Y`, `E[uv]/(E[u]E[v])` is between 0.58 and 0.81, about 0.65. The reason is visible
modulo 9:

| `z mod 9` | `E[u]` | `E[v]` | why |
|---|---|---|---|
| 2 | 5.2 | 10.2 | `4z = 8 mod 9` branches again; `(2z-1)/3 = 1 mod 3` |
| 5 | 3.9 | 0.0 | `(2z-1)/3` is a multiple of 3: nothing feeds it but doublings |
| 8 | 1.0 | 20.0 | the odd predecessor of `4z` is a multiple of 3; `(2z-1)/3 = 2 mod 3` |

(`src/branch_corr.py 20 8`, octaves 6 to 8). A proof of the bounded second moment has to
control this dependence at all depths.

**What is needed.** After the first `K` ticks nothing about `n` is random any more, and a
proof must show that the later ticks are nevertheless generic. In Tao's proof the source of
fresh randomness is the 3-adic residue of the landing point: its high 3-adic digits are
nearly uniform given the low ones (fine-scale mixing of Syracuse variables, his
Proposition 1.14 as I recall it), and through the Chinese remainder theorem and the size of
the number they become uniform binary digits. The 2026 preprints that claim natural density
describe exactly this step (for instance "an l1 mixing theorem ... transferred from the
residue model to uniformly chosen integers in long intervals"). Corollary 2 is a substitute
that uses only sizes, and `sqrt(K)` is what it costs.

**How slowly the 3-adic residue takes over, measured.** Three exact computations, none of
them a proof of anything.

*The Syracuse law modulo `3^n`* (`src/syracuse_mix.py`; `x_n = 2^{-a}(1 + 3 x_{n-1})` with `a`
geometric, the residue of the value after `n` odd steps). Let `f_n` be its law and
`Osc(m, n)` the L1 distance between `f_n` and the law with the same residue modulo `3^m` and
uniform higher digits.

| `n` | `3^n max f_n` | `3^n sum f_n^2` | `Osc(n-1, n)` | `Osc(n-2, n)` | `Osc(n-4, n)` |
|---|---|---|---|---|---|
| 5 | 11.0 | 3.53 | 0.297 | 0.443 | 0.727 |
| 8 | 37.3 | 4.93 | 0.213 | 0.299 | 0.459 |
| 12 | 189.6 | 6.80 | 0.151 | 0.210 | 0.312 |
| 15 | 640.2 | 8.21 | 0.120 | 0.167 | 0.245 |

The largest density grows like `(3/2)^n`, and the second moment grows linearly, by 0.46 to
0.47 per digit over the whole range `n = 3..15`: the critical second moment of the previous
paragraph, seen from the other side. One more 3-adic digit is still 12% away from uniform at
`n = 15`, and the distance falls roughly like `n^{-0.8}` in this range. Tao's bound (any
negative power of `m`) is an asymptotic statement; at these sizes the mixing is slow.

*The same with the number of halvings fixed* (`src/syracuse_sum.py`), which is what a start
from one block sees. For `n = 12` odd steps and sum 24 (the typical value) the distance for
one more digit is 0.157, as without conditioning; for sum 30 it is 0.026, for sum 18 it is
0.71. The residues equidistribute once there are many more valuation sequences than residues,
and not before.

*The landing density against its 3-adic residue* (`bin/passage 28 20`, last table). Let `u`
be the landing density at `Y = 2^20` of the starts in `B(28)`, normalized to mean 1. The share
of its variance that is not explained by the residue of `y` modulo `3^m` together with the
position of `y` in the block (64 bins) is 0.97, 0.71, 0.56, 0.48, 0.42 for `m = 0, ..., 4`; with
8 bins it is 0.35 at `m = 6`. The low 3-adic digits explain a part of the landing density,
slowly more with each digit, as the mechanism predicts; they do not explain it at any depth a
count could use.

## What a local bound for the odd-step count would give

The factor `sqrt(h)` in Theorem 12 is the number of pairs `(o, t)`. Here the count of
Theorem 12 is done inside sub-windows. It then carries one more parameter, which measures how
concentrated the pairs `(o, t)` are inside a sub-window, and it gives a sufficient condition
for removing the factor: a bound for the probability that two members of a window reach the
floor of the window after the same number of ticks and odd steps. That is a statement about
pairs of starts, the kind of quantity the handoff works with. It is not proved here, and it
is not shown to be necessary. Propositions 15 and 16 are proved; Corollary 17 is conditional.

A fourth independent pass went through this section line by line and enumerated about 40
million (start, stage) instances with its own code. It found no error in Propositions 15 and
16 or in Corollary 17 as a conditional statement. Its corrections to the hypothesis and to
the remarks are applied below, and its measurements on windows that end at a power of two
are reported in remark 3.

### Proposition 15 (one leg, exactly)

For a word `w = e_1 ... e_j` with `o` ones, the `i`-th of them at position `s_i + 1`, put
`c_w = sum_{i=1}^{o} 3^{o-i} 2^{s_i}`, so that `T^j(x) = (3^o x + c_w)/2^j` for every `x` whose
first `j` parities are `w`. Let `j >= 1`, `E >= 0`, `L >= 1`, and let `I` be an interval of
`2^j 3^E L` consecutive non-negative integers. Then for every word `w` of length `j` and every
residue `xi` modulo `3^E`:

(i) exactly `L` members of `I` have the word `w` and the residue `xi`;

(ii) their images under `T^j` are `L` consecutive terms of a progression of difference
     `3^{o+E}`;

(iii) these images are congruent to `2^{-j} (c_w + 3^o xi)` modulo `3^{o+E}`.

*Proof.* The word of `x` is determined by `x mod 2^j`, one residue for each word. By the
Chinese remainder theorem the members of `I` with word `w` and residue `xi` form one residue
class modulo `2^j 3^E`: `L` integers with consecutive differences `2^j 3^E`. On them `T^j` is
affine with slope `3^o/2^j`, which gives (ii), and `2^j T^j(x) = 3^o x + c_w` is congruent to
`3^o xi + c_w` modulo `3^{o+E}`, which gives (iii). ∎

Checked by enumeration (`src/check_handoff.py`, N12). Two things can be read off.

*All free digits are used after `h` ticks.* With `E = 0`, `L = 1`, `j = h`: each word of
length `h` belongs to one start `x` of the window `[X, X + 2^h)`, and `T^h(x)` is the only
integer in `[ (3^o X + c_w)/2^h, (3^o X + c_w)/2^h + 3^o )` congruent to `2^{-h} c_w` modulo
`3^o`. Since `0 <= c_w/2^h < (3/2)^o`, the images of the words with `o` ones lie in an
interval of length `3^o + (3/2)^o`, and where they lie in it is decided by the residues
`2^{-h} c_w mod 3^o` (up to one of two candidates, between which the offset `c_w/2^h`
decides): the Syracuse residue with length and weight fixed. Whatever is uniform
about the image of a window after `h` ticks is uniform because these residues are. A second
generation of free binary digits would need them to be equidistributed in L1, above some
coarse modulus `3^m`, with an error that can be summed over the generations. This is the
3-adic mixing of the previous section, with the sum of the valuations fixed.

*Sub-windows differ by translations.* Starts `x` and `x + 2^j i` have the same word of length
`j`, and by (ii) their images differ by `3^o i`. So after `j` ticks the picture of the `i`-th
sub-window of length `2^j` is the picture of the first one with the point of each word moved
by `3^o i`. Inside a sub-window the first `j` parities are exactly uniform; everything later
is a function of them and of `i`.

### Proposition 16 (the count through sub-windows)

In the setting of Theorem 12 let `1 <= j <= m - 1` and `rho_j <= 1/2`. Cut `[X, X + H)` into the
`2^{b_j}` sub-windows `J = [x_J, x_J + M)`, `M = 2^{h - b_j}`, `x_J = X + iM`. For a sub-window
`J` and a pair `(o, t)` let `N_J(o, t)` be the number of `n` in `J` that are good up to stage
`j` and make `o` odd steps in `t` ticks up to their passage below `Y_j`. Put

    lambda_j = max over J and (o, t) of  N_J(o, t) / M,
    pi_j     = mean over J of  sum over (o, t) of  ( N_J(o, t) / M )^2,

the largest share of a sub-window held by one pair, and the probability that two members of
the same sub-window, drawn independently from a sub-window drawn at random, are good with
the same pair. Let
`beta_j = |V_j| ( (2 + kappa_j 2^{-b_j})/(1 - rho_j) + 1 ) ( 2 (kappa_j + 2)/(1 - rho_j) + 1 )`. Then
the number of `n` that are good up to stage `j` and have the word of `y_j` in `V_j` is at most

    (a)   3 (D_j + 1) beta_j lambda_j 2^{h - b_j},

    (b)   H ( 3 (D_j + 1) beta_j 2^{-b_j} pi_j )^{1/2}.

*Proof.* Fix `(o, t)`, put `A = 3^o/2^t`, and let `n` in `J` be good up to stage `j` with this
pair and landing point `y`. By Lemma 11(b), `A n <= y < A n + kappa_j` and
`A n >= (1 - rho_j) y`. From `A X <= A n <= y < Y_j` we get `A M < Y_j M / X = 2`, hence

    A x_J  <=  y  <  A x_J + 2 + kappa_j.                                (*)

From `A n >= (1 - rho_j) Y_j/2` and `n < 2X` we get `A M > (1 - rho_j)/2`. As in the proof of
Theorem 12, at most `|V_j| ( (2 + kappa_j 2^{-b_j})/(1 - rho_j) + 1 )` integers are landing
points of this pair with a word in `V_j`. If a start of `J` with this pair lands on such a
`y`, then `A x_J` lies in `(y - 2 - kappa_j, y]` by (*). The numbers `A x_J` of the different
sub-windows are `A M > (1 - rho_j)/2` apart, so at most `2 (kappa_j + 2)/(1 - rho_j) + 1`
sub-windows qualify for a given `y`. So the starts in question that have the pair `(o, t)` lie
in a set `B(o, t)` of at most `beta_j` sub-windows, and their number is at most the sum of
`N_J(o, t)` over `J` in `B(o, t)`. There are at most `3 (D_j + 1)` pairs.

(a) Each `N_J(o, t)` is at most `lambda_j M`.

(b) By Cauchy's inequality, first over the sub-windows of `B(o, t)` and then over the pairs,

    sum_{(o,t)} sum_{J in B(o,t)} N_J(o, t)
        <=  sum_{(o,t)} beta_j^{1/2} ( sum_J N_J(o, t)^2 )^{1/2}
        <=  ( 3 (D_j + 1) beta_j )^{1/2} ( sum_J sum_{(o,t)} N_J(o, t)^2 )^{1/2},

and the last double sum is `2^{b_j} pi_j M^2 = pi_j H^2 2^{-b_j}`. ∎

Checked by enumeration on the configurations of N11 (`src/check_handoff.py`, N13): the
inclusion (*), the spacing, the number of (sub-window, pair) that hold a failing start, and
both bounds. As for Theorem 12, the enumeration tests the steps of the proof and not the
constants of the final bounds: at these sizes the right side of (a) exceeds `H` in almost
every stage, and the fourth pass found the count never above 0.2 per cent of (a) and 4 per
cent of (b).

So in Theorem 12(i) the `j`-th term may be replaced by (a) or by (b). With `lambda_j = 1`,
(a) is Theorem 12 up to a bounded factor (between 2 and 7); the point is what happens if
`lambda_j` or `pi_j` is small. `Y_j = 2X/M` lies between `x_J/M` and `2 x_J/M`: the passage below `Y_j` is the descent
of the sub-window `J` to its own floor. So `pi_j` is governed by the following property of
windows, a statement about pairs of starts.

**Hypothesis P(alpha)**, for `0 < alpha <= 1/2`. There is a constant `Pi` such that for every
`k >= 1`, every integer `x >= 2^k` and every real `Y` with `x/2^k < Y <= 2x/2^k`: the number of
ordered pairs `(n, n')` of integers in `[x, x + 2^k)` for which `tau_Y(n) = tau_Y(n')` is
finite and `o_Y(n) = o_Y(n')` is at most `Pi 4^k / k^alpha`.

In words: two members of a window, chosen at random, reach the floor of the window after the
same number of ticks and odd steps with probability at most `Pi/k^alpha`. (`Y` may be below 2
here; `tau_Y` and `o_Y` are defined as in the Setting.) For good starts in the setting of
Proposition 16 the first-passage values of two such members are less than `kappa_j + 2`
apart, by (*). A normal spread of the pair `(o, t)` over about `sqrt(k)` values corresponds
to `alpha = 1/2`. A bound `Lambda/k^alpha` for the largest share of one pair implies
`P(alpha)`, because the shares add up to at most 1; `P(alpha)` is the weaker assumption.

The hypothesis is stated for every window because that is the simplest form. Corollary 17
uses less: only the mean over the `2^{b_j}` aligned sub-windows of one window, only floors
above `Z`, and only `k >= (1 - theta) h/2`. Remark 3 below shows that the difference
between "every window" and "the mean" is visible in the data.

### Corollary 17 (conditional)

Assume `P(alpha)`. Then for `theta` in `(log4(3), 1)` there is a constant `C` such that for
all `h >= 2`, `H = 2^h`, all integers `X >= H` and all real `Z >= 2`

    #{ n in [X, X + H) : T^s(n) >= (X/H) Z for all s >= 0 }
        <=  C h^{(1/2 - alpha)/2} (log(hZ))^{1/4} (1 + log Z)^{1/2} Z^{-c(theta)/2} H.

Hence, under `P(alpha)` with `alpha < 1/2`, all but `o(H)` of the integers of a window have an
iterate below `(X/H)(log2 H)^p` for every `p > (1/2 - alpha)/c(1)`; and under `P(1/2)` they
have an iterate below `(X/H)(log2 log2 H)^p` for every `p > 1/(2c(1)) = 9.9911...`.

The price is the rate: the bound has `Z^{-c/2}` where Corollary 13 has `Z^{-c}`, so it is
the better of the two only for `Z` below about `h^{(1/2 + alpha)/c}`. (With a bound
`Lambda/k^alpha` for the largest share, part (a) keeps `Z^{-c}` and gives the same
thresholds.) And the statement with `log2 log2 H` has content one exponential later than
Corollary 13: for `p = 10.5` it says nothing before `h = 2^(2^38)`.

*Proof.* The proof of Corollary 13 with Proposition 16(b) for the stages `1 <= j <= m - 1`. We
may assume `Z >= 2^{2/(1-theta) + 2}` (otherwise enlarge `C`), `Z < 2^{h+1}` and `h >= h_0`;
the levels, `m`, `w_i` and `lambda` are as there, and all bounds of that proof on `b_j`,
`kappa_j`, `rho_j`, `|V_j|` and `D_j + 1 <= C_1 lambda sqrt(h)` hold. (That proof used
`Z >= h^{1/(2c)}` only to make `Z` large enough for the levels to decrease strictly; the
bound on `Z` assumed here does the same.) In particular `beta_j <= 91 kappa_j |V_j|`, since
`kappa_j >= 1`, and `|V_j| <= (2^{-c b_j} + 4 h^{-1} Z^{-c}) 2^{b_j}`. For `1 <= j <= m - 1`,
`h - b_j >= h - b_1 >= (1 - theta) h - 2 >= (1 - theta) h/2` once `h_0 >= 4/(1 - theta)`. A
sub-window `J = [x_J, x_J + M)` satisfies `x_J >= H > M` and `x_J/M < Y_j <= 2 x_J/M`, and a
pair of good starts with the same pair has a common finite `tau_{Y_j}`; so every pair counted
by `pi_j` is counted by `P(alpha)` for the window `J`, `k = h - b_j` and `Y = Y_j`, and
`pi_j <= Pi ((1 - theta) h/2)^{-alpha}`. By Proposition 16(b) the `j`-th term is
at most

    C_4 H ( Pi lambda )^{1/2} h^{(1/2 - alpha)/2} ( (b_j 2^{-c b_j})^{1/2} + (h^{-1} Z^{-c} b_j)^{1/2} ).

The `b_j` are distinct integers above `log2 Z - 1`, so the first terms sum to at most
`C_5 (log2 Z)^{1/2} Z^{-c/2}`; and `sum_j sqrt(b_j) <= C_6 sqrt(h)`, so the second terms sum to
at most `C_6 Z^{-c/2}`. Add `|V_0| <= (2^{-ch} + 4 h^{-1} Z^{-c}) 2^h` and use
`lambda <= (ln(hZ))^{1/2}`. For the last statements take `Z = h^p` and `Z = (log2 h)^p`. ∎

**What is known about `P(alpha)`.** Nothing is proved. Four remarks.

1. *It is the handoff's kind of statement with the inequality reversed.* Step 1 of the handoff
   bounds from above the probability that near neighbours have not met. `P(alpha)` asks that
   two members of a window are at equal counts, and then within `kappa + 2` of each other,
   only rarely by the time the window reaches its floor. For two random members of a window
   of length `2^k` the first `k` parities are independent (Proposition 15), so at a fixed
   tick `s <= k` their odd-step counts are equal with probability exactly
   `binom(2s, s)/4^s`, about `1/sqrt(pi s)`. This is the analogue of `P(1/2)` at a fixed tick
   inside the free range. `P(alpha)` is about the first passage, which happens after about
   `4.8 k` ticks. (Lemma 2 of `notes/pair-chain.md` is the same walk for a fixed difference,
   read at the ticks where it changes; Theorem 1 there is a lower bound for not having met.)

2. *What would follow.* `P(1/2)` replaces the height `(log n)^{9.99}` of Corollary 9 by
   `(log log n)^{9.99}`, with the caveats on the rate and on the sizes stated after
   Corollary 17. Any `alpha > 0` lowers the exponent, to `(1/2 - alpha)/c(1)`.

3. *Measured.* First for random windows. Up to `k = 20`: `src/subwindow.py 40 h b`, the window
   of `2^h` integers after a random 40-bit `X` (32-bit for `h >= 24`), cut into 16 sub-windows
   of length `2^k`, each followed to `Y = 2X/2^k`. From `k = 24`: `bin/floor k`, single windows
   at a random `x` with `k + 20` binary digits, 16, 8, 4 and 2 of them.

   | `k` | same pair for two members, mean | times `sqrt(k)` | largest share of one pair, mean | largest share, largest seen |
   |---|---|---|---|---|
   | 8 | 0.063 | 0.18 | 0.134 | 0.172 |
   | 10 | 0.053 | 0.17 | 0.124 | 0.224 |
   | 12 | 0.044 | 0.15 | 0.102 | 0.146 |
   | 14 | 0.037 | 0.14 | 0.089 | 0.121 |
   | 16 | 0.035 | 0.14 | 0.092 | 0.176 |
   | 18 | 0.031 | 0.13 | 0.080 | 0.117 |
   | 20 | 0.028 | 0.125 | 0.071 | 0.092 |
   | 24 | 0.026 | 0.127 | 0.072 | 0.109 |
   | 26 | 0.026 | 0.131 | 0.079 | 0.099 |
   | 28 | 0.022 | 0.118 | 0.062 | 0.077 |
   | 30 | 0.020 | 0.108 | 0.051 | 0.062 |

   The fourth pass reproduced the rows up to `k = 20` with its own code, and saw larger
   maxima on other samples (a largest share of 0.28 at `k = 8`). For random windows, and for
   the mean, the data agree with a decay like `1/sqrt(k)`. Windows of `2^30` integers say
   nothing about a limit.

   *Windows that end at a power of two are different*, as the fourth pass found. For the
   window `[2^1000 - 2^k, 2^1000)`, followed to `Y = 2x/2^k`, I get

   | `k` | 8 | 10 | 12 | 14 | 16 |
   |---|---|---|---|---|---|
   | same pair, this window | 0.094 | 0.105 | 0.124 | 0.106 | 0.077 |
   | same pair, four random 1000-bit windows | 0.051 to 0.063 | 0.048 to 0.054 | 0.037 to 0.052 | 0.034 to 0.038 | 0.029 to 0.035 |
   | largest share of one pair, this window | 0.18 | 0.24 | 0.29 | 0.27 | 0.18 |

   and the review reports 0.12 to 0.16 up to `k = 20` at the floor `2^{1000-k}`. There is no
   decay in this range. The reason is that `2^N - r` has the parities of `-r` for `N` ticks,
   and the trajectories of negative integers end in three cycles, where the odd-step count
   takes few values. This does not refute `P(1/2)`, whose constant may be large, but the
   data give no support for a bound that is uniform over all windows with the constant
   0.13 that the random windows suggest. Corollary 17 needs the mean over the sub-windows of
   one window, and such a window contains at most one sub-window of this kind for each
   power of two it meets.

4. *Most common pairs are meetings, and the whole window is smoother than its parts.* For
   the window of `2^20` starts and sub-windows of length `2^14` (`src/subwindow.py 40 20 6`),
   two members of a sub-window have the same pair at the floor with probability 0.037, and
   with probability 0.030 they have the same pair and are on the same value: four times
   out of five a common pair is a meeting at equal counts. So for windows far above their
   length, as here, `P(alpha)` is in substance a bound for the probability that two members
   have met at equal counts by the time the window reaches its floor. (For `x = 2^k` every
   pair ends on the value 1 and the statement is about total stopping times.) For two
   members of the whole window the probability of a common pair at the same level is 0.019,
   half as large, and the distribution of the pair `(o, t)` over a sub-window is at total
   variation distance 0.32 to 0.46 from its distribution over the window (mean 0.39). On
   this configuration, then, a sub-window is not close to the window in total variation.

So a bound for the probability that two members of a window reach its floor synchronously
would remove the factor `sqrt(log n)` that separates Corollary 9 from a bound with a power
of `log log n`. The converse is not shown: the factor might be removable in another way. In
Tao's argument the place of such a bound is taken by the mixing of the 3-adic residue; what
the 2026 preprints do I have not read.

## What this changes in the picture of `notes/findings.md`

1. **The multiplicative landing statement of §4.4 and §5 holds, with a polylogarithmic
   loss.** For a prefix event `U` on the first `s` ticks (for instance "the comparison edge
   has not met within `s` ticks", probability `O(1/sqrt(s))` by the pair estimate; a residue
   class such as `8a + 1` is itself a prefix event) and any set `E` at a lower level `Y` with
   `2^s Y <= X`, Lemma 3 gives, for trajectories with at most `O <= Y` odd steps,
   `Pr(U and landing in E) <= (O+1)(O+4) Pr(U) dens(E)` up to the factor `1/(1 - O/(2Y))`. So
   a loss in the sense of Section 4 has probability at most

       (pair estimate at s ticks) x O^2 x (density of late starts at the landing level),

   where the late set is taken with the budget reduced by the odd steps spent on the way.
   This is the product the handoff's wide-window remark was looking for. It turns the missing
   estimate into a statement about late density at lower levels with a polylogarithmic loss.

2. **In descent form the programme closes.** If "hit" means "the trajectory has come below
   `Z`", late starts have density at most `C K^{1/2} (log KZ)^{3/2} Z^{-c}` by Corollary 9. No
   band, shortfall or budget bookkeeping is needed for that.

3. **What remains for the tree of 1 is at the bottom, not at the top.** Every bound here is a
   power of `K` times `Z^{-c}` with `c <= 0.05`. With `Z = 2^71`, the verified range, `Z^{-c}`
   is 0.085 and Corollary 6 is void for every `K`. Theorem 8 with exact tails, asked only to
   stay below a fixed fraction of the block, stops near `2^500`: the greedy levels of
   `descent_bound2.py K 0` give `2^513` for `K = 1000` (bound 0.76 of the block) and `2^572`
   for `K = 10^4` (0.79); an independent search with the bound at most one half gave `2^503`
   and `2^556`. With two or more stages the term of the last stage alone exceeds the size of
   the block when the target is `2^71`, and a single block reaches `2^71` with a bound of at
   most one half only for `K <= 87`. So beyond the single-block range the method never
   reaches `2^71`. Density one for the tree of 1 needs a statement about heights that stay
   bounded while `n` grows, and no argument of this kind produces one.

4. **The target itself may need restating.** One of the 2026 preprints (Mazur) states that
   for every `a` not divisible by 3 the starts whose orbit reaches `a` have positive lower
   density, with the corollary that if a single orbit fails to reach 1, the failing starts
   have positive lower density. If that holds, "the tree of 1 has density one" is equivalent
   to the conjecture itself, and the realistic targets are an explicit positive density and
   explicit rates. See `notes/literature-2026.md`.
