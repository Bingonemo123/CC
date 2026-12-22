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
proved here. Lemma 18 is a version of Corollary 6.3 of the paper with explicit constants.
Lemma 19 and Theorem 20 are a small change in Sections 6 and 7 of the paper, of the kind
that its Remark 1.16 calls "plausibly attainable from the methods in this paper". Lemma 21
and Theorem 22 are the argument that turns it into a statement about windows.

Two further consequences are in the second half: a central limit theorem for the number of
Syracuse steps that a window needs to come down (Corollary 26), with an unconditional upper
bound for the handoff's hit counts and the full normal law of `r` if every orbit reaches 1
(Corollary 27); and the law of the sum of the first `n` valuations for all `n` up to about
`2.41 h` (Corollary 29).

What has been checked, and by whom, is in the last section: two independent reviews of the
first half (Lemma 18 to Corollary 25) found no error that affects a statement. The proof
still rests on Proposition 7.3 of the paper, which neither I nor the reviewers re-proved.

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
interval `I'_t` may contain no odd integer). The left side is at most `2 + q`, so the lemma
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
`Z` that tends to infinity, where that corollary needs `Z >= (log H)^p`, `p > 9.99`. For large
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
height `(X/H)(log H)^p`, `p > 9.99`. Here the height is `(X/H) 2^{B+1}` and the number is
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
the window is asymptotically normal, with mean `2.409 h` and standard deviation
`5.289 sqrt(h)`.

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
probability of this for `Geom(2)^n`, `n <= L_j/2`, is at most `C L_j e^{-c L_j} <= L_j^{-1}`,
so the addendum applies. The `N < 2^{-B}(X + 2^h)` are a proportion at most `2^{2-B}` of the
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
`0.0754/sqrt(h) = 0.107/sqrt(i)` at half-level `i = 2h`, which is the peak of the density of
`r` measured in `notes/findings.md` §3.3. The corollary does not give that local statement:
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

so two independent members of the window have the same sum of valuations after `n`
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

## What this does and does not give

* It says nothing about reaching 1. Like every result in this folder it concerns descent
  to a bounded multiple of the natural floor of the window.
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
  different quantity.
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
* The second half (the addendum, Corollaries 26 and 27, Theorem 28, Corollary 29) was
  written after these reviews. Its review is recorded below once it is done.
