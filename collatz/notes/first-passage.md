# First passage: a pointwise landing bound, and descent to polylogarithmic height

`notes/findings.md` ends at one obstacle: the pair estimate controls the set of late starts
only *additively*, and the missing estimate needs *multiplicative* control of where a
trajectory lands (a rare set at a lower level must be hit rarely). This note proves such a
landing bound by counting, with a loss of `(log n)^2`, and draws the consequences.

**Status.** Lemmas 1 to 4 and Theorem 5 are proved here in full; the combinatorial parts are
checked exhaustively on small blocks (`src/check_handoff.py`, N5 to N8). The proof is one page
and uses nothing beyond Terras's parity-vector argument and an interval count. Whether
Theorem 5 is in the literature could not be checked: the sites that would settle it are not
reachable from this environment. It should be read by someone who can check before it is
quoted. It is weaker than Tao's theorem in the height reached and stronger in the kind of
density; it says nothing about reaching 1.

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

## Corollary 2 (pointwise landing bound)

Let `X >= Y >= 2`, let `y` be an integer in `[Y/2, Y)` and `0 <= o <= Y`. The number of
integers `n` in `[X, 2X)` with `Pass_Y(n) = y` and `o_Y(n) = o` is at most

    2 ( o X / (Y - o/2) + 1 ).

Consequently, for `0 <= O <= Y` and any set `E` of integers in `[Y/2, Y)`,

    #{ n in [X, 2X) : Pass_Y(n) in E, o_Y(n) <= O }  <=  |E| ( O(O+1) X / (Y - O/2) + 2(O+1) ).

*Proof.* Fix also `t`. By Lemma 1, `n` lies in the interval
`[ y (1 - o/(2Y)) 2^t/3^o , y 2^t/3^o ]`, of length `(o/2)(y/Y) 2^t/3^o`. If the interval meets
`[X, 2X)` then `2^t/3^o < 2X / (y (1 - o/(2Y)))`, so its length is less than `o X/(Y - o/2)`
and it contains at most `o X/(Y - o/2) + 1` integers. For given `o` the same inequalities put
`2^t` in `[3^o X/y, 4 * 3^o X/y)` (using `o <= Y`), which contains at most two powers of two.
Sum over `o <= O`. ∎

A uniform choice in `[Y/2, Y)` has weight `2/Y` per point, and `X` starts are distributed over
`Y/2` values. So the bound says: **the law of the first-passage value of a uniform start in
`[X, 2X)`, restricted to trajectories with at most `O` odd steps, has density at most about
`O^2/2` with respect to the uniform law on `[Y/2, Y)`**, whatever the ratio `X/Y`.

## Lemma 3 (product form)

Let `U` be a set of residues modulo `2^s`. In the setting of Corollary 2,

    #{ n in [X, 2X) : n mod 2^s in U, Pass_Y(n) in E, o_Y(n) <= O }
        <=  |E| |U| ( O(O+1) X / ((Y - O/2) 2^s) + 4(O+1) ).

In particular, if `2^s Y <= X`, an event determined by the first `s` parities and an event
determined by the first-passage value satisfy
`Pr(both, o_Y <= O) <= (O+1)(O+4)/(1 - O/(2Y)) * Pr(U) * |E|/Y`.

*Proof.* The same intervals: among `L + 1` consecutive integers at most `|U| (L/2^s + 2)` have
their residue in `U`. ∎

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

`H2` being the binary entropy in bits. `c(0.9) = 0.0132`, `c(0.99) = 0.0453`, and `c` tends to
`0.0500` as `theta` tends to 1.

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

For `theta` as above there is a constant `C` such that for all `K` and all `Z >= 2`

    #{ n in B(K) : the trajectory of n never goes below Z }  <=  C K^2 Z^{-c(theta)} 2^K.

Hence, with `theta = 0.99`: for every `A < 0.037`, all but `O(x / (log x)^A)` of the integers
`n <= x` have an iterate below `(log2 n)^45`.

*Proof.* The claim is empty unless `K^{2/c} < Z < 2^{K+1}`, so `log2 Z` is large and the levels
decrease strictly down to it (they do while `l_j >= 2/(1 - theta)`). The levels are distinct
integers, so `sum_j 2^{-c l_j} <= 2^{-c l_{m-1}}/(1 - 2^{-c})`; `l_j <= theta^j K + 2/(1 - theta)`
gives `O <= 2K/(1 - theta)` for large `K`; and if `m` is least with `2^{l_m + 1} <= Z` then
`l_{m-1} >= log2(Z) - 1`. For the second statement take `Z = K^45`:
`K^2 Z^{-0.0453} = K^{-0.038}`, and sum over the blocks below `x`. ∎

Evaluated without the simplifications (`src/descent_bound.py`, exact binomial tails,
`theta = 0.99`): among starts with `K` binary digits, all but a fraction `2^-10` go below

| `K` | height reached | single block, `2^(0.7925 K)` |
|---|---|---|
| 1500 | `2^861` | `2^1189` |
| 10^4 | `2^1016` | `2^7925` |
| 10^5 | `2^1162` | `2^79250` |
| 10^6 | `2^1304` | `2^792500` |

A tenfold increase of `K` adds about 145 to the exponent, 44 per doubling of `K`: the height
is `K^44` up to a constant, and the constant is large. The bound overtakes the single-block
exponent near `K = 1100` (at `K = 1000` it gives `2^798`).

## How this compares

| | height reached by almost all `n` | density | tools |
|---|---|---|---|
| Terras 1976 | `n` | natural | parity vectors |
| Allouche 1979 | `n^0.869` | natural | parity vectors |
| Korec 1994 | `n^0.7925` | natural | parity vectors |
| Tao 2019 | any `f(n)` tending to infinity | logarithmic | 3-adic mixing of Syracuse variables |
| Theorem 5 | `(log n)^45` | natural, with a rate | parity vectors and Corollary 2 |

(The first four rows are quoted from memory.) The exponent `0.7925` is what one block of
parity vectors gives. Going further means starting again from the landing point, whose law is
not uniform; Corollary 2 says it is uniform up to a factor `O^2`, which is enough because the
exceptional sets of Lemma 4 are thin by a power. The method cannot reach Tao's conclusion:
at height `Z` the bound is `K^2 Z^{-c}`, which needs `Z` larger than a power of `K = log2 n`.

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

- the largest density is about `log2 Y`, far below the proved `O^2/2`, and does not depend on
  where the trajectories start;
- the second moment is constant, 3.03.

The exceptional sets of Lemma 4 (density 0.2 to 0.4 at these small sizes) are hit in
proportion to their size: landing probability divided by density is 0.98 to 1.02 in every
case tried (`passage`, and N8).

**What a proof of either observation would give.** If the second moment were bounded
uniformly, `sum_y N(y)^2 <= C0 (2X/Y) X` for all `X >= Y`, then by Cauchy's inequality
`Pr(Pass_Y(n) in E) <= sqrt(C0 |E| / (Y/2))`, the factor `K^2` in Corollary 6 disappears, and

    Pr( the trajectory of n never goes below Z )  <=  C Z^{-c/2}   uniformly in n.

That is the statement "almost all orbits attain almost bounded values" in natural density
with a power rate. The second moment counts pairs of starts in `[X, 2X)` with the same first
passage, so the open statement is: two independent starts coalesce above height `Y` with
probability `O(1/Y)`. This is the pair problem of the handoff, asked for pairs at a common
height instead of neighbours, and it is the natural target for the pair-chain technique.

## Lemma 7 (merge identity for the second moment)

For a start `n` in `[X, 2X)` call the values `n, T(n), ...` before the first passage below
`Y` its *path*. Let `A(w)` be the number of starts whose path contains `w`, and `R` the number
of pairs `(n, s)` with `s >= 1` and `T^s(n)` on the path of `n` and in `[X, 2X)`. Then

    sum_y N(y)^2  =  X + 2R + 2 sum over z = 2 mod 3 of A(2z) A((2z-1)/3).

*Proof.* Count ordered pairs of starts with the same first passage. Equal starts give `X`,
pairs on one path give `2R`. Otherwise let `z` be the first common value of the two paths. A
path cannot enter a first passage `y` from `(2y-1)/3 < Y`, so `z >= 2y >= Y`, and the two paths
enter `z` from its two predecessors `2z` and `(2z-1)/3`. Conversely a start through `2z` and a
start through `(2z-1)/3` first meet at `z`, because a path visits `z` once. ∎

Checked exactly for four blocks (N9). The merge term carries almost everything: at
`K = 16`, `Y = 2^10` the normalized second moment 3.018 splits as 2.952 from merges and 0.066
from the first two terms. So

    second moment  =  (Y/2) x Pr( two independent starts merge above Y )  +  O(Y/X),

and the constant 3.03 is a property of the branch points: it is the correlation between the
number of starts feeding `z` through its even predecessor and through its odd one, summed
over `z >= 3Y/2` with weight `1/z^2`. A proof that the second moment is bounded has to bound
that correlation. Cauchy's inequality applied to it returns the second moment of a higher
level with a constant above 1, so it does not close; an exact decorrelation between the trees
above `2z` and above `(2z-1)/3` is needed.

## What this changes in the picture of `notes/findings.md`

1. **The multiplicative landing statement of §4.4 and §5 holds, with a polylogarithmic
   loss.** For a prefix event `U` (for instance "the comparison edge has not met within `s`
   ticks", probability `O(1/sqrt(s))` by the pair estimate) and any set `E` at a lower level,
   Lemma 3 gives `Pr(U and landing in E) <= O^2 Pr(U) dens(E)` (the constant is about
   `O^2/2`; a residue class such as `8a + 1` is itself a prefix event). So a loss in the sense of
   Section 4 has probability at most

       (pair estimate at s ticks) x O^2 x (density of late starts at the landing level),

   where the late set is taken with the budget reduced by the odd steps spent on the way.
   This is the product the handoff's wide-window remark was looking for. It turns the missing
   estimate into a statement about late density at lower levels with a loss `K^2`.

2. **In descent form the programme closes.** If "hit" means "the trajectory has come below
   `Z`", late starts have density at most `C K^2 Z^{-c}` by Corollary 6. No band, shortfall or
   budget bookkeeping is needed for that.

3. **What remains for the tree of 1 is at the bottom, not at the top.** Every bound here has
   the form `K^2 Z^{-c}` with `c <= 0.05`. With `Z = 2^71`, the verified range, `Z^{-c}` is
   0.085 and the bound is void for every `K`. Even with the measured constant in place of
   `K^2` it stays void. The reason is Lemma 4: a block of `l`-bit numbers is known to descend
   only up to an exceptional density `2^{-0.05 l}`, and for `l` near 71 that is several
   percent. Density one for the tree of 1 needs a statement about heights that stay bounded
   while `n` grows, and no argument of this kind produces one.
