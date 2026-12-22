# First passage: a pointwise landing bound, and descent to polylogarithmic height

`notes/findings.md` ends at one obstacle: the pair estimate controls the set of late starts
only *additively*, and the missing estimate needs *multiplicative* control of where a
trajectory lands (a rare set at a lower level must be hit rarely). This note proves such a
landing bound by counting and draws the consequences.

## Status

**Proved here.** Lemmas 1 to 4 and 7, Theorems 5 and 8, Corollaries 2, 6, 9 and 10, Lemma 11.
The finite parts are checked exhaustively on small blocks (`src/check_handoff.py`, N5 to N10).
A second, independent pass re-derived every step and re-tested every finite statement with
its own code; it found no error in Theorem 5 or Corollary 6, and its corrections (constants,
wording, omitted details in the proof of Corollary 6, the range in which the statements have
content) are incorporated. Lemma 7, Theorem 8 and Corollaries 9 and 10 were written after that
pass and are covered only by the exhaustive check N10 and by my own reading.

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
self-contained derivation with machine checks of every finite step, and a precise account of
where the method stops. It says nothing about reaching 1.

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
`K`; for Theorem 8 it adds about 36, 11 per doubling.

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
    interval of length `Delta_j` that does not depend on `n`, and takes at most `Delta_j + 1`
    values;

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
`o_i`. Summing, `o = o_0 + ... + o_{j-1}` lies in an open interval of length `Delta_j`.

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

With the notation above, if `kappa_j <= Y_j/2` for `1 <= j <= m-1`, then

    #{ n in B(K) : T^s(n) >= Y_m for all s >= 0 }
        <=  |F_0 u Bad_0|  +  sum_{j=1}^{m-1} |F_j u Bad_j| ( Delta_j + 1 ) 2 ( 2 kappa_j 2^K / (Y_j - kappa_j) + 1 ).

*Proof.* A start that is good up to stage `m` goes below `Y_m`, as in Theorem 5. Any other
start has a least `j <= m-1` with `y_j` in `F_j u Bad_j`, and is good up to stage `j`. For
`j >= 1` there are at most `Delta_j + 1` values of `o` by Lemma 7(a) and, for each of them and
each `y` in `F_j u Bad_j`, at most `2(2 kappa_j 2^K/(Y_j - kappa_j) + 1)` starts by
Lemma 7(c). ∎

Relative to the mean `2^{K+1}/Y_j`, the loss at level `Y_j` is `2 kappa_j (Delta_j + 1)` in
place of `O(O+1)/2`. Here `kappa_j` is about `1.2 (d_{j-1} + 2 w_{j-1})`, a quantity of the
size of `l_j = log2 Y_j` (in Theorem 5 it was `O/2`, of the size of `K`), and `Delta_j` is
about `9.6 sum_i w_i`, of the size of `sqrt(K log K)` when `w_i` is a few standard deviations
`sqrt(l_i)/2` (in Theorem 5 it was `O`).

## Corollary 9

For `theta` in `(log4(3), 1)` there is a constant `C` such that for all `K >= 2` and all real
`Z >= 2`

    #{ n in B(K) : T^s(n) >= Z for all s >= 0 }  <=  C K^{1/2} (log(K Z))^{3/2} Z^{-c(theta)} 2^K.

Hence for every `p > 1/(2 c(1)) = 9.9912` and every `q < p c(1) - 1/2`, all but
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

## Corollary 10 (the descent takes the expected time)

Let `gamma = g/2 = 1 - log2(3)/2 = 0.2075`, the mean loss of height in bits per tick. For
every `eps > 0` there is `C(eps)` such that for all `n <= x` outside a set of size `o(x)`,
with `Z = (log2 n)^{C(eps)}`:

    tau_Z(n)  =  (1/gamma + O(eps)) log2 n,        o_Z(n)  =  (1/(2 gamma) + O(eps)) log2 n.

That is, the trajectory needs `4.82 log2 n` ticks, `2.41 log2 n` of them odd steps, to come
down to polylogarithmic height, as the random model predicts.

*Proof.* Use Theorem 8 with the levels of Theorem 5 and `w_i = eps (1 - theta) l_i / 2`.
Then `|Bad_j| <= 4 exp(-eps^2 (1-theta)^2 l_j / 2) 2^{l_j}`, again a power of the height, and
the loss `2 kappa_j (Delta_j + 1)` is at most a power of `K`; so the count is `o(2^K)` when
`Z` is a large power of `K`. For a good start, Lemma 7(a) and `2 w_i <= eps (d_i + 2)` give
`o_i = (d_i/g)(1 + O(eps)) + O(1)` and `tau_i = o_i log2(3) + d_i + O(1)`. Summing over the
`O(log K)` stages, `o = (K/g)(1 + O(eps))` and `tau = (2K/g)(1 + O(eps))`. ∎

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
| Corollary 9 | `(log n)^p`, `p > 9.9912` | natural, with a rate | the same and Lemma 7 |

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

## Lemma 11 (merge identity for the second moment)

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

**The exponent `c`.** `2^{-c(1) l}` is, up to a power of `l`, the true proportion of `l`-bit
numbers that do not go below their own size within `l` ticks. To do better one has to follow
those numbers further, and after `l` ticks they form a set no larger than the exceptional set
of the next level, so counting gives nothing.

**The second moment is exactly critical.** Read backwards, a value `w` has the predecessor
`2w`, and also `(2w-1)/3` when `w = 2 mod 3`, one time in three. If `A(w)` behaves like
`phi X/w`, the two predecessors contribute `phi/2` and `3 phi/2`. For the `p`-th moment the
factor per generation is `2^{-p} + (1/3)(3/2)^p`, which is 1 for `p = 1` (conservation of
mass) and again for `p = 2`: `1/4 + 3/4 = 1`. So the squared density is conserved along the
tree and every branch point adds the cross term of Lemma 11 on top: without a barrier the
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
   is 0.085 and Corollary 6 is void for every `K`. Theorem 8 with exact tails, asked only for
   a bound below 1, reaches `2^513` for `K = 1000` and `2^572` for `K = 10^4`
   (`descent_bound2.py K 0`); beyond the single-block range (`K` up to about 89) it never
   reaches `2^71`. Density one for the tree of 1 needs a statement about heights that stay
   bounded while `n` grows, and no argument of this kind produces one.

4. **The target itself may need restating.** One of the 2026 preprints (Mazur) states that
   for every `a` not divisible by 3 the starts whose orbit reaches `a` have positive lower
   density, with the corollary that if a single orbit fails to reach 1, the failing starts
   have positive lower density. If that holds, "the tree of 1 has density one" is equivalent
   to the conjecture itself, and the realistic targets are an explicit positive density and
   explicit rates. See `notes/literature-2026.md`.
