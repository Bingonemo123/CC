# Descent in every window, from the 3-adic mixing in Tao's paper

**Status.** Theorem 22 below says: in every window `[X, X + 2^h)`, all but a proportion
`C_A / B^A` of the odd integers have a Syracuse iterate below `2^B (1 + X/2^h)`, for every
`A`. This removes the factor `sqrt(log n)` of `notes/first-passage.md` completely: the height
`(X/H)(log H)^{9.99}` of Corollary 13 there becomes `(X/H) Z` for any `Z` that tends to
infinity, and for `X = 0` it is Tao's theorem in natural density with a rate.

The proof is not self-contained. It uses three statements of

> T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*,
> Forum Math. Pi 10 (2022), e12; arXiv:1909.03562v5

as they are stated there (T1, T2, T3 below). T3 is the hardest step of that paper, its
Proposition 7.3. I read the paper for this (version 5 of the arXiv text). Everything else is
proved here. Lemma 18 is Corollary 6.3 of the paper with its constants written out.
Lemma 19 and Theorem 20 are a small change in Sections 6 and 7 of the paper, of the kind
that its Remark 1.16 calls "plausibly attainable from the methods in this paper". Lemma 21
and Theorem 22 are the argument that turns it into a statement about windows.

What has been checked, and by whom, is in the last section. The same conclusion for `X = 0`
(natural density, any threshold) is claimed by preprints of 2026; I have not read them and
do not know their arguments or whether they cover short windows.

## Notation

`Syr(N)` is the largest odd divisor of `3N + 1`, for odd `N >= 1`. For a tuple
`a = (a_1, ..., a_n)` of positive integers, `|a| = a_1 + ... + a_n` and
`a_[i,j] = a_i + ... + a_j`. As in the paper,

    F_n(a) = sum_{m=1}^{n} 3^{n-m} 2^{-a_[m,n]},        Aff_a(x) = 3^n 2^{-|a|} x + F_n(a),

and `a^(n)(N)` is the tuple of the first `n` valuations of the Syracuse orbit of `N`, so that
`Syr^n(N) = Aff_{a^(n)(N)}(N)`. Reduction modulo `3^k` is the ring homomorphism from `Z[1/2]`
to `Z/3^k`. `Geom(2)^n` is a tuple of `n` independent variables with `P(a = k) = 2^{-k}`,
`k >= 1`; I write `p_n(t) = P(|Geom(2)^n| = t) = binom(t-1, n-1) 2^{-t}`. For a function `c`
on `Z/3^n` and `0 <= m <= n`,

    Osc_{m,n}(c) = sum_{Y in Z/3^n} | c(Y) - 3^{m-n} sum_{Y' = Y mod 3^m} c(Y') |.

`||P - Q||` is the sum of `|P(w) - Q(w)|` over all points `w` (twice the total variation
distance). `log2 3 = 1.58496...`.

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

This is Corollary 6.3 of the paper. I give the proof because the constants in the paper's
version do not close as they are written there (with the threshold `C_A^2 log n` of its
(6.8) and the deviation `C_A (sqrt(j log n) + log n)` of its (6.12), the sum in its proof is
not below `3^n`); a larger multiple of `C^2 Lambda` in the threshold repairs it, and that
changes nothing else.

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

## Theorem 20 (fine-scale mixing jointly with the sums)

For every `A > 0` there is a constant `C_A` with the following property. Let
`1 <= m <= n`, `0 <= p <= n`, let `g_1, g_2 : Z -> [0, 1]`, let `(a_1, ..., a_n) = Geom(2)^n`,
`X_n` as in Lemma 19, and

    gamma(Y) = E( 1[X_n = Y mod 3^n]  g_1(a_[1,p])  g_2(a_[p+1,n]) ),      Y in Z/3^n.

Then `Osc_{m,n}(gamma) <= C_A m^{-A}`.

With `g_1 = g_2 = 1` this is Proposition 1.14 of the paper. With `p = n` and `g_1` the
indicator of one value it says that the offset is mixed at fine scales *for each value of
the sum* `|a|` separately; that is the property of the whole affine map `Aff_a` which
Remark 1.16 of the paper asks for.

*Proof.* I follow Section 6 of the paper and mark the changes. `Osc` is a seminorm and
`Osc_{m,n}(c) <= 2 sum_Y |c(Y)|`; in particular `Osc_{m,n}(gamma) <= 2`, so the claim is
trivial for bounded `m`.

*Step 1: the range `0.9 n <= m <= n`.* I show `Osc_{m,n}(gamma) <= n^{-A}` for
`n >= n_0(A)`. Put `Lambda = log2 n`. Fix `C = C(A) >= 3` so large that the event

    E :   | a_[i,j] - 2 (j - i + 1) | <= C ( sqrt((j - i + 1) Lambda) + Lambda )   for all 1 <= i <= j <= n

has `P(not E) <= n^{-A-1}` for large `n`; this is possible by T2 and the union bound over
the `n^2` pairs (the paper's (6.3)). Put `D = 4 C^2` and `tau = n log2 3 - D Lambda`. On `E`
we have `a_[1,n] > tau` for large `n`, so there is a unique `k` in `[0, n)` with

    a_[1,k] <= tau < a_[1,k+1].                                                             (3)

Let `B_k` be the event (3) (for different `k` these events are disjoint), `E_k` the event
that the inequalities of `E` hold for `1 <= i <= j <= k + 1`, and `C_{k,l}` the event
`a_[1,k+1] = l`. All three depend on `a_1, ..., a_{k+1}` only. On `E_k` and `B_k`:

  * `2k - C(sqrt(k Lambda) + Lambda) <= a_[1,k] <= tau`, so `k <= 0.8 n` for large `n`;
  * `tau < l = a_[1,k+1] <= tau + a_{k+1} <= tau + 2 + 2 C Lambda <= n log2 3 - 3 C^2 Lambda`;
  * the tuple `(a_1, ..., a_{k+1})` satisfies the hypotheses of Lemma 18.

One more event is needed for the weight: if `p <= k + 1`, let `D_{l'}` be the event
`a_[1,p] = l'`; on `E_k` at most `n` values of `l'` occur. If `p > k + 1`, let `D_{l'}` be
the sure event (one value of `l'`).

For an event `F` write `gamma_F(Y) = E( 1[X_n = Y] g_1 g_2 1_F )`; then
`Osc(gamma_F) <= 2 P(F)`. Since `gamma = gamma_{not E} + sum_k gamma_{E, B_k}` and
`gamma_{E, B_k} = gamma_{E_k, B_k} - gamma_{E_k, B_k, not E}`, and the `B_k` are disjoint,

    Osc_{m,n}(gamma) <= 4 P(not E) + sum_{k, l, l'} Osc_{m,n}(eta_{k,l,l'}),
    eta_{k,l,l'}(Y) = E( 1[X_n = Y] 1[E_k, B_k, C_{k,l}, D_{l'}] g_1(a_[1,p]) g_2(a_[p+1,n]) ),

where the sum is over at most `n^3` triples with `k <= 0.8 n` and `l` as above. It suffices
to prove `Osc_{m,n}(eta) <= n^{-A-4}` for each such `eta = eta_{k,l,l'}`.

By Cauchy's inequality and Plancherel's theorem on `Z/3^n` (the paper's (6.10) and the
displays after it),

    Osc_{m,n}(eta)^2  <=  sum over xi not in 3^{n-m} Z/3^n of  | eta^(xi) |^2,
    eta^(xi) = E( chi_xi(X_n) 1[E_k, B_k, C_{k,l}, D_{l'}] g_1 g_2 ),

where `chi_xi(x) = exp(-2 pi i xi (x mod 3^n)/3^n)`. On `C_{k,l}`,

    X_n = F_{k+1}(a_{k+1}, ..., a_1) + 3^{k+1} 2^{-l} X',        X' = sum_{r=1}^{n''} 3^{r-1} 2^{-a'_[1,r]},

with `n'' = n - k - 1` and `a' = (a_{k+2}, ..., a_n)`; the blocks `(a_1, ..., a_{k+1})` and
`a'` are independent. The weight also splits. If `p <= k + 1`, then on `C_{k,l}` and
`D_{l'}` it equals `g_1(l') g_2(l - l' + a'_[1,n''])`. If `p > k + 1`, it equals
`g_1(l + a'_[1,p-k-1]) g_2(a'_[p-k,n''])`. In both cases it is a constant in `[0, 1]` times a
function `G_2` of `a'` with values in `[0, 1]` that depends on `a'` only through the two
sums `a'_[1,q]` and `a'_[q+1,n'']` for one `q`. Therefore `eta^(xi) = U(xi) V(xi)` with

    |U(xi)| <= | E( chi_xi(F_{k+1}(a_{k+1}, ..., a_1)) 1[E_k, B_k, C_{k,l}, D_{l'}] ) |,
    V(xi)   =  E( chi_xi( 3^{k+1} 2^{-l} X' ) G_2 ).

*Bound for `V`.* Let `xi` not lie in `3^{n-m} Z/3^n`; write `xi = 3^j xi_1` with
`0 <= j < n - m <= 0.1 n` and `xi_1` not divisible by 3. Put `N = n'' - j`; then
`N >= n - 0.8 n - 1 - 0.1 n >= n/20` for `n >= 20`. We have
`chi_xi(3^{k+1} 2^{-l} x) = exp(-2 pi i xi_2 (x mod 3^N)/3^N)` with `xi_2 = xi_1 2^{-l} mod 3^N`,
which is not divisible by 3, and `X' mod 3^N` depends on `a'_1, ..., a'_N` only: it is the
`X_N` of these variables. Averaging `G_2` over the last `j` variables gives a function with
values in `[0, 1]` of `(a'_[1,q'], a'_[q'+1,N])` with `q' = min(q, N)`. So Lemma 19 applies
with `N` variables and gives `|V(xi)| <= C'_{A'} N^{-A'} <= C'_{A'} (n/20)^{-A'}` for every
`A'`. (In the paper this is the place where Proposition 1.17 is applied; the weight `G_2` is
the only difference.)

*Bound for `U`.* By Plancherel's theorem,

    sum over all xi of |U(xi)|^2 <= 3^n sum_Y P( F_{k+1}(a_{k+1}, ..., a_1) = Y mod 3^n, E_k, B_k, C_{k,l}, D_{l'} )^2.

By Lemma 18 each `Y` comes from at most one tuple `(a_1, ..., a_{k+1})`, and a tuple has
probability `2^{-l}`; the extra event `D_{l'}` only removes tuples. So the right side is at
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
Let `m >= max(20, n_0(A))`; for smaller `m` the claim is trivial. Take `n_0 = n` and
`n_{i+1} = max(m, ceil(0.9 n_i))` until `n_r = m`; since `n_i >= 20`, the sequence decreases
strictly and `n_i >= 1.05 n_{i+1}` except possibly at the last step. Step 1 applies to each
pair `(n_{i+1}, n_i)` and gives `Osc_{m,n}(gamma) <= sum_i n_i^{-A} <= C m^{-A}`. ∎

## The model laws

For a real interval `I = [u, u + l)` with `u >= 0`, an integer `M >= 0` and a probability
law `nu` on `Z/3^M`, let `mu(I, nu)` be the probability law on the odd integers `y` of `I`
with `mu(y)` proportional to `nu(y mod 3^M)`. (For `M = 0` it is the uniform law on the odd
integers of `I`.)

A *tilted Syracuse law of level `M`* is a law on `Z/3^M` of the form

    nu(r) = E( g(|a''|) 1[ F_M(a'') = r mod 3^M ] ),      a'' = Geom(2)^M,

for a function `g >= 0` with `E g(|a''|) = 1`; `sup g` is its *tilt bound*.

## Lemma 21 (one stage)

Let `nu` be a tilted Syracuse law of level `M >= 0` with tilt `g` and tilt bound `Theta`,
let `I = [u, u + l)` with `u >= 0`, let `n >= 1`, `1 <= M' <= n`, `beta >= n`, and let `S` be
a set of integers in `[n, beta]`. Put `K = l / (2^{beta+1} 3^M)` and assume `K >= 4`. Let `y`
have the law `mu(I, nu)`, and put `t = |a^(n)(y)|`, `y' = Syr^n(y)`. For `t >= n` put

    I'_t = 3^n 2^{-t} I,      g'_t(s) = p_{n-M'}(t - s) / p_n(t),      nu'_t = the tilted Syracuse law of level M' with tilt g'_t.

Then

    sum_{t, z} | P(t = t, y' = z) - p_n(t) mu(I'_t, nu'_t)(z) |
        <=  2 P( |Geom(2)^n| not in S ) + 16/K + Theta sum_{t in S} Osc_{M', n+M}(gamma_t),

where `gamma_t(R) = E( 1[F_{n+M}(a'', a) = R mod 3^{n+M}] 1[|a| = t] g(|a''|)/Theta )` for
independent `a'' = Geom(2)^M`, `a = Geom(2)^n`. By Theorem 20 each term of the last sum is
at most `C_A M'^{-A}`.

In words: after `n` Syracuse steps, the sum `t` of the valuations has the law it would have
for independent valuations, and given `t` the new point is again distributed like
`mu(I', nu')` on the image interval, with a new tilted Syracuse law of level `M'`.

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

*(iii) First comparison.* Let `Q_1` be the law of `(t, y')` in the following model: `a` is
`Geom(2)^n`, `r` has the law `nu`, independently, `t = |a|`, and `y'` is uniform on
`L(R(a, r), I'_t)`. By (i) and (ii), the true law of `(t, y')` and `Q_1` satisfy

    || true - Q_1 ||  <=  2 P( |Geom(2)^n| not in S ) + 2/K + 3/K + 6/K.

(The part with `t` in `S`: `3/K` from (i) and `6/K` from (ii), summed over the tuples `a`
with `|a|` in `S` and over `r`. The part with `t` not in `S`: at most the mass of that part
under both laws; under `Q_1` it is `q = P(|Geom(2)^n| not in S)`, and under the true law at
most `q + 2/K`, because the true mass of `{t in S}` is at least `(1 - 2/K)(1 - q)`.)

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
be `Q_1` with `rho_t` replaced by `rho_t^b` for `t` in `S`. Then
`||Q_1 - Q_2|| <= Theta sum_{t in S} Osc_{M', n+M}(gamma_t)`.

*(vi) Third comparison.* Under `Q_2` and given `t` in `S`, the probability of an odd `z` in
`I'_t` is `3^{M'-n-M} nu'_t(z mod 3^{M'}) / |L(z, I'_t)|`.
Under `mu(I'_t, nu'_t)` it is `nu'_t(z mod 3^{M'})` divided by a normalising sum between
`3^{n+M-M'}(K_t - 1)` and `3^{n+M-M'}(K_t + 1)`. The two differ by a factor between
`1 - 2/(K-1)` and `1 + 2/(K-1)`, so the laws are at distance at most `4/K`.

*(vii) The new coarse law.* By (2), `nu'_t` is the law of `F_{M'}` of the last
`M'` entries of `a` (here `M' <= n` is used), for `a = Geom(2)^n` conditioned on `|a| = t`.
The last `M'` entries of such a tuple take the value `a*` with probability
`2^{-|a*|} p_{n-M'}(t - |a*|)/p_n(t)`. So `nu'_t` is the tilted Syracuse law of level `M'`
with tilt `g'_t`.

Adding (iii), (v) and (vi) gives the bound (with `15/K` in place of `16/K`). ∎

## Theorem 22 (every window)

For every `A > 0` there is a constant `C_A` such that for all integers `h >= 1` and
`X >= 0` and every real `B >= 1`

    #{ N odd, X <= N < X + 2^h :  Syr^k(N) >= 2^B (1 + X/2^h) for all k >= 0 }  <=  C_A B^{-A} 2^h.

*Proof.* Fix `A >= 1`. Constants `C_1, C_2, ...` and `L_*` depend on `A` only. We may
assume `B >= L_*`, since otherwise the claim holds with `C_A = L_*^A`, and `B < h`, since
otherwise `2^B (1 + X/2^h) > N` for every `N` in the window.

*The stage rule.* A *state* is a triple `(L, M, Theta)`: the binary logarithm of the length
of an interval, a level, and a tilt bound. For a state with `L > B` put

    M'     = ceil( L^{1/4} ),
    beta   = floor( L - M log2 3 - A log2 L ) - 1,
    lambda = ceil( C_1 sqrt(A L log L) ),
    n      = floor( (beta - lambda)/2 ),
    S      = { t : |t - 2n| <= lambda }.

For `L >= L_*` and `M <= 2 L^{1/4}` we have `n >= lambda`, `M' <= n`, `S` inside `[n, beta]`,
`K = 2^L/(2^{beta+1} 3^M) >= L^A`, and, by T2, `P(|Geom(2)^n| not in S) <= L^{-A}` if `C_1` is
large. For `t` in `S` the next interval has the logarithm

    L' = L + n log2 3 - t,       0.75 L <= L' <= 0.85 L,

because `n = L/2 - O(L^{1/2} log L)` and `2 - log2 3 = 0.415...`. The next level is `M'`,
and `M' <= 2 L'^{1/4}`. The next tilt bound is

    Theta' = sup_s p_{n-M'}(s) / p_n(t)  <=  L^{C_2}       for t in S,

because `p_{n-M'}(s) <= C` and, for `|t - 2n| <= lambda`,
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

*The model.* In the model process the `t_{j+1}` are drawn, given the history, as
`|Geom(2)^n|` with the `n` of the stage rule, and `y_j` given the history has the law
`mu(I_j, nu_j)`, where `nu_{j+1}` is the law `nu'_{t_{j+1}}` of Lemma 21.

*Comparison.* Let `e_j` be the distance `|| . ||` between the true and the model law of
`(history, y_j)` (failed histories included, as a single state). The stage is a
deterministic map applied to `(history, y_j)`, so it does not increase the distance, and by
Lemma 21 and Theorem 20 (with `A'` in place of `A`)

    e_{j+1} <= e_j + E_model ( 2 L_j^{-A} + 16 L_j^{-A} + Theta_j (2 lambda_j + 1) C_{A'} M'_j{}^{-A'} ).

Here `Theta_j <= (L_j/0.75)^{C_2}`, `lambda_j <= L_j`, and `M'_j >= L_j^{1/4}`; with
`A' = 4 (A + C_2 + 2)` the last term is at most `L_j^{-A}` for `L_j >= L_*`. So each stage
adds at most `19 L_j^{-A}`. Along a history that has not failed, `L` decreases by a factor
at most `0.85` per stage and the stages that are run have `L_j > B`; so
`sum_j L_j^{-A} <= B^{-A}/(1 - 0.85^A)`, and `e_J <= C_3 B^{-A}`.

*Conclusion.* In the model, a history fails with probability at most
`sum_j L_j^{-A} <= C_3 B^{-A}`, and otherwise `y_J` lies in `I_J`, whose right end is
`3^{nu} 2^{-S} (X + 2^h) = 2^{L_J - h} (X + 2^h) <= 2^B (1 + X/2^h)`. Hence under the true
law

    P( Syr^{k}(N) < 2^B (1 + X/2^h) for some k )  >=  1 - 2 C_3 B^{-A}.

The window has `2^{h-1}` odd integers. ∎

## Consequences

**Corollary 23 (the map `T`, windows).** For every `A` there is `C_A` such that for all
`h >= 1`, `H = 2^h`, all integers `X >= H` and all real `Z >= 2`

    #{ n in [X, X + H) : T^s(n) >= (X/H) Z for all s >= 0 }  <=  C_A (log Z)^{-A} H.

*Proof.* If `Z >= 2H` there is nothing to prove, since `n < X + H <= 2X <= (X/H) Z`. Let
`Z < 2H` and `B = log2(Z/3)`, so `B <= h`; if `B < 1` the bound holds with `C_A = (log 6)^A`.
Write `n = 2^v m` with `m` odd; the orbit of `n` under `T` contains `m` and all `Syr^k(m)`.
For a fixed `v < h` the odd `m` with `2^v m` in the window lie in an interval of length
`2^{h-v}` starting at `X/2^v`, which is covered by the window `[X_v, X_v + 2^{h-v})`,
`X_v = floor(X/2^v)`, and one more integer. Theorem 22 for that window has the threshold
`2^B (1 + X_v/2^{h-v}) <= 2^B (1 + X/H) <= 2^{B+1} X/H < (X/H) Z`, and bounds the number of
exceptional `m` by `C_A B^{-A} 2^{h-v} + 1`. Let `w = ceil(A log2 B)`. Summing over
`v < h - w` gives at most `2 C_A B^{-A} H + h` exceptional `n`; the `n` with `v >= h - w`
number at most `2^w + 1 <= 2 B^A + 1`. Since `B <= h`, both `h` and `B^A` are at most
`C'_A B^{-A} 2^h`. ∎

This contains Corollary 13 of `notes/first-passage.md` and replaces its exponent: all but
`o(H)` of the integers of a window have an iterate below `(X/H) Z(H)` for *any* function `Z`
that tends to infinity.

**Corollary 24 (natural density).** For every `A` there is `C_A` such that for all `x >= 2`
and `Z >= 2`

    #{ n <= x : T^s(n) >= Z for all s >= 0 }  <=  C_A x (log Z)^{-A}.

In particular, for every function `f` with `f(n) -> infinity`, the set of `n` whose orbit
goes below `f(n)` has natural density 1.

*Proof.* Let `Z >= 4` and `B = log2 Z - 1`. For `i >= 1`, Theorem 22 with `X = 2^i`,
`h = i` says that at most `C_A B^{-A} 2^i` of the odd `m` in `[2^i, 2^{i+1})` have no
Syracuse iterate below `2^{B+1} = Z`. An `n <= x` without an iterate below `Z` is
`2^v m` with such an `m`; for each `v` these number at most
`sum_{i : 2^{i+v} <= x} C_A B^{-A} 2^i <= 2 C_A B^{-A} x/2^v`, and the sum over `v` is at most
`4 C_A B^{-A} x`. For the last statement put `f~(x) = inf_{n >= x} f(n)`, which tends to
infinity; the `n` in `(x/2, x]` whose orbit does not go below `f(n)` do not go below
`f~(x/2)`, and their number is `o(x)`; sum over the dyadic ranges. ∎

This is the theorem of Tao's paper with natural density in place of logarithmic density,
and with the rate `(log Z)^{-A}` for every `A` in place of `(log Z)^{-c}` for one `c > 0`
(his Theorem 3.1).

**Corollary 25 (the funnel).** In the setting of Theorem 22 with `B < h`, all but
`C_A B^{-A} 2^h` of the odd integers of the window have an iterate in a set of at most
`C_A ( sqrt(h log h) + B ) B 2^B` integers that depends only on `X`, `h`, `B` and `A`.

*Proof.* By the comparison in the proof of Theorem 22, with probability at least
`1 - C B^{-A}` the history does not fail and `y_J` is an odd integer of `I_J`. The interval
`I_J = 3^{nu} 2^{-S} I_0` is determined by the total number `nu` of Syracuse steps and the
total `S` of the valuations. `L_J = h - nu (2 - log2 3) - (S - 2 nu)` lies in `(0.75 B, B]`,
and `|S - 2 nu|` is at most the sum of the `lambda_j`, which is at most
`C sqrt(A h log h)` because the `L_j` decrease geometrically. So `nu` takes at most
`C ( sqrt(A h log h) + B )` values, for each of them `S` takes at most `B` values, and each
interval has at most `2^B` odd integers. ∎

Corollary 13 of `notes/first-passage.md` had `(log H)^{p + 1/2}` integers at height
`(X/H)(log H)^p`, `p > 9.99`. Here the height is `(X/H) 2^{B+1}` and the number is
`sqrt(h log h)` times a function of `B` alone. A factor `sqrt(h)` cannot be avoided in a
count by the pair (number of Syracuse steps, sum of the valuations): that pair takes about
`sqrt(h)` values.

## What this does and does not give

* It says nothing about reaching 1. Like every result in this folder it concerns descent
  to a bounded multiple of the natural floor of the window.
* The constants `C_A` are not computed. They contain the constants of Proposition 7.3 of
  the paper, which are not explicit there. The explicit statements of
  `notes/first-passage.md` (Theorem 8, Theorem 12, `src/descent_bound2.py`) keep their
  value for that reason: they are the only ones here with numbers.
* The rate is `B^{-A}` for every `A`, inherited from the `n^{-A}` of Proposition 7.3. The
  heuristic rate is exponential in `B`.
* The hypothesis `P(alpha)` of `notes/first-passage.md` is not proved by this. Theorem 22
  makes it unnecessary for the descent statement. Whether two members of a window share the
  pair (odd steps, ticks) at the first passage below the floor with probability
  `O(1/sqrt(k))` is a statement at margin `B = O(1)`, where the comparison above has an
  error of order 1.
* For the handoff: the window average of its Section 4 needs, for a window, a bound on
  the members that fail to come down. Corollary 23 gives that for every window with any
  slowly growing margin, where before it needed the margin `(log H)^{9.99}`.

## How it was checked

* `src/check_handoff.py`, checks N14 to N16.
  N14: the conditional product formula of Section 7.1 of the paper, value by value of the
  pair sums (this is what lets the weight of Lemma 19 through), and the reduction used for
  odd `p`. N15: identities (1), (2), the splitting of `X_n` at a prefix sum, injectivity and
  the mechanism of Lemma 18. N16: Lemma 21 end to end in exact arithmetic on small cases:
  the set identity of step (ii), the counts of step (i), the tilt formula of step (vii), and
  the inequality of the lemma itself with its constants.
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
* Independent review: not yet done at the time of writing this line; see the end of the
  file once it has been.
