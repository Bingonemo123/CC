# The pair chain: an independent derivation of the pair estimate, and its floor

The handoff's Step 1 states that for `N` consecutive terms of a progression of odd difference
and a shift `h >= 1`,

    Pr( r(n+h) != r(n) )  <=  C sqrt( (1 + ln h) / ln N ),

with the proof in `synchronized.md` and `meeting-transfer.md`. Those drafts are not in this
repository. This note rebuilds the statement from scratch as far as could be done with full
rigour, says exactly which part is only outlined, and proves that the order `1/sqrt(ln N)` is
the best that synchronous meeting can give.

Lemmas 1 to 4 and Theorem 1 are **proved**. Proposition 5 (the upper bound with its
rate) is left as the **outline** it was first written as. The same statement is proved in
a preprint of November 2026 (Petojević and Tamura, arXiv:2611.39424v1, Theorem 13.19),
which was read for this repository; see the note after Proposition 5. It is also **proved
in full** in the later parts of this note, by the mechanism of that preprint, written out
in the coordinates of this note and checked step by step. The result is theirs.

* Lemmas 5 to 7, Proposition 6, Theorem 2, Corollary 3: for every shift `c != 0` the
  proportion `f_t(c)` of the starts `n` for which `n` and `n + c` have not met within `t`
  ticks tends to 0, and for every `eps` it is at most `eps` as soon as
  `t >= L(eps) log2(2 + |c|) + t_*(eps)`. This is what `notes/window-mixing.md` needs for its
  section on the share of an invariant set in an octave. **Reviewed once** by an independent
  reader, who derived every step again and tested it with programs of their own: no error;
  one case missing in the older proof of Lemma 4 (b), and points of wording. All are
  applied.
* Lemmas 8 and 9, Theorem 3: the rate, `f_t(c) <= C sqrt( (1 + log2(2 + |c|))/t )`.
  Corollary 5 is the estimate of the handoff's Step 1 as the handoff states it.
* Corollaries 4 and 6: what this says about any two sets that are closed under the map,
  such as two trees. A window of `W` consecutive integers at the height `x` almost never
  contains members of a closed set and of its complement if `W sqrt(log W)` is small
  against `sqrt(log x)`; a closed set of positive density contains long runs of
  consecutive integers; and if every run of a bounded number of consecutive integers
  contains a start that reaches 1, then almost every integer reaches 1.
* Corollaries 7 and 8, given Mazur's theorems: either every integer reaches 1, or the
  starts that do not reach 1 begin runs of about `c sqrt(log x/log log x)` consecutive
  non-reachers at a positive proportion of the integers, and both kinds of start occur in
  every window `[X, X + X (log X)^{-0.0375})` for large `X`.

The part from Lemma 8 to Corollary 6 has had one independent review (no error in the proofs;
the statement of Corollary 6 (d) and several remarks were corrected). Corollaries 7 and 8
have had one independent review (no error; one step of a proof and several remarks were
corrected).

## Setting

`T(n) = n/2` for even `n`, `(3n+1)/2` for odd `n`. Fix `t` and draw `n` uniformly from `2^t`
consecutive integers (or from `2^t` consecutive terms of a progression of odd difference).
Then the parities `x_0, ..., x_{t-1}` of `n, T(n), ..., T^{t-1}(n)` are independent fair bits:
`n mod 2^t` and the parity word determine each other.

For the pair `(n, n+h)` let, at a given tick, `u` be the trajectory with fewer odd steps so far
(at tick 0, `u` is the trajectory of `n`; when the counts become equal again the labels are
kept, and they are exchanged only in row 5 of Lemma 1), `v` the other, `J >= 0` the
difference of the counts and

    g = v - 3^J u.

The two trajectories have *met* when `J = 0` and `g = 0`: same tick, same number of odd steps,
same value. From then on they coincide, so `r(n) = r(n+h)` provided the meeting precedes the
first visit to 1.

## Lemma 1 (transition rules)

One tick maps `(J, g)` as follows.

| `g` | `u` | new `J` | new `g` |
|---|---|---|---|
| even | even | `J` | `g/2` |
| even | odd | `J` | `(3g + 1 - 3^J)/2` |
| odd | even | `J + 1` | `(3g + 1)/2` |
| odd | odd, `J >= 1` | `J - 1` | `(g - 3^(J-1))/2` |
| odd | odd, `J = 0` | `1`, roles swap | `(1 - 3g)/2` |

*Proof.* `v = 3^J u + g`, so `u` and `v` have the same parity exactly when `g` is even. Apply
`T` to both and recompute `v' - 3^{J'} u'`. For instance when `g` is odd and `u` is odd with
`J >= 1`: `u' = (3u+1)/2`, `v' = v/2`, and `v' - 3^{J-1} u' = (v - 3^J u - 3^{J-1})/2`. ∎

The rules involve `u` only through its parity, and conditionally on the first `s` parities of
`n` the parity of `u` at tick `s` is a fair bit (if `u` is the trajectory of `n+h` its parity is
`x_s` plus the parity of `g`). So for `s < t` the pair `(J, g)` is a Markov chain driven by
independent fair bits. Checked against direct iteration in `src/check_handoff.py` (N2).

## Lemma 2 (the walk)

`J` changes exactly at the ticks where `g` is odd. Let `D` be the signed difference of the
odd-step counts (`J = |D|`). Read at the ticks where it changes, `D` is, until the meeting, a
simple symmetric random walk on the integers started at 0.

*Proof.* Rows 3 to 5: when `g` is odd exactly one of the two trajectories is odd, which one is
decided by the fair parity of `u`, and that trajectory gains one odd step. ∎

## Lemma 3 (when a meeting happens)

The trajectories meet at tick `s + 1` if and only if at tick `s` the state is `J = 1`, `g = 1`
and `u` is odd.

*Proof.* The new state `(0, 0)` can come from row 1 or 2 only with `J = 0` and `g = 0`, which is
already a meeting, and from row 4 only with `J = 1` and `(g - 1)/2 = 0`. ∎

## Theorem 1 (floor)

Let `h` be odd, `t >= 2`, `m = floor(t/2)`. For `n` uniform on `2^t` consecutive integers,

    Pr( the trajectories of n and n+h have not met within t ticks )
        >=  binom(2m, m) / 4^m  >=  1 / (2 sqrt(m)).

*Proof.* `g = h` is odd at tick 0, so the walk of Lemma 2 leaves 0 immediately. By Lemma 3 a
meeting requires a return of the walk to 0. At most `t` steps of the walk are made in `t`
ticks, and a simple random walk has no zero among its first `2m` or `2m + 1` steps with
probability `binom(2m, m)/4^m`. ∎

For `h = 2^k h'` with `h'` odd the first `k` ticks only halve `g`, and the bound holds with
`t - k`. Exhaustive check on full residue systems for `t = 8, 12, 16, 18` (N3):
unmet fractions 0.680, 0.640, 0.615, 0.606 against floors 0.273, 0.226, 0.196, 0.186.

Consequently every bound for `Pr(r(n+h) != r(n))` obtained from synchronous meeting within the
first `log2 N` ticks is at least `0.8 / sqrt(log2 N)`. The handoff's exponent `1/2` is sharp
for the method; only the constant and the dependence on `h` can change.

## Lemma 4 (two structural inputs for the upper bound)

Put `q = |g| / 3^J`.

**(a) Drift.** In every state, one of the two values of the next bit gives
`q' <= q/2 + 1/6` and the other gives `q' <= 3q/2 + 1`.

*Proof.* Rows 1, 2: `q/2`, and at most `(3q + 1 + 3^{-J})/2`. Rows 3, 4: at most
`q/2 + 1/(2·3^{J+1})`, and at most `3q/2 + 1/2`. Rows 3, 5 (the case `J = 0`, `g` odd): both
at most `q/2 + 1/6`. ∎

Hence `E[(q' + 4)^{1/2}] <= 0.984 (q + 4)^{1/2}` whenever `q >= 40`: then
`q/2 + 1/6 + 4 <= 0.55 (q + 4)` and `3q/2 + 1 + 4 <= 1.5 (q + 4)`, and
`(0.55^{1/2} + 1.5^{1/2})/2 < 0.984`. So `(q_s + 4)^{1/2}` is a supermartingale with geometric
drift outside a bounded set: starting from `q = h` it falls below 40 within `O(ln h)` ticks
except with exponentially small probability, and `E (q_s + 4)^{1/2}` is bounded uniformly in
`s` after that. This is where `1 + ln h` comes from.

**(b) Steering.** From every state other than `(0, 0)` some parity word leads to a meeting, and
from the states with `J <= 1` and `|g| <= 120` one of length at most 12 does.

*Proof.* If `J >= 1` and `g = 0`, take `u` odd once (row 2), which gives
`g = (1 - 3^J)/2 != 0`. If `J >= 1` and `g != 0`: while `g` is even take `u` even, which halves
it; when `g` is odd take `u` odd, which lowers `J` by one. Repeating this reaches `J = 0`; the
last step is from `(1, g)` with `g` odd to `(0, (g-1)/2)`, a meeting if `g = 1`. If `J = 0` and
`g != 0` is even, halve it. If `J = 0` and `g` is odd, take `u` even to reach
`(1, (3g+1)/2)`, where `g` is not 0, and go down again as before: the next visit to `J = 0`
has `|g|` at most `(3|g| + 3)/4`, which is smaller once `|g| > 3`. The remaining states are
finite: `(0,1) -> (1,2) -> (1,1) -> met`, `(0,-1) -> (1,2)`,
`(0,3) -> (1,-4) -> (1,-2) -> (1,-1) -> (0,-1)`, `(0,-3) -> (1,-4)`, and `(0, ±2)` halves.
(The case `J = 1`, `g = 0` was missing in the first version of this proof; a reviewer found
it. It is the state `(1, 0) -> (1, -1) -> (0, -1)`.) ∎

Both parts were also checked by machine: the drift inequality on 2·10^5 random states, and
steering by breadth-first search over all `J <= 1`, `|g| <= 3000` (no unreachable state;
longest shortest meeting word 12 for `|g| <= 120`, 19 for `|g| <= 3000`).

## Proposition 5 (upper bound; outline)

*Claim.* `Pr(not met within t ticks) <= C sqrt((1 + ln h)/t)` with an absolute constant `C`.

*Outline.* Call a tick an *attempt* when `J <= 1` and `q <= A` for a fixed large `A`. By
Lemma 4(b) an attempt is followed by a meeting within a bounded number of ticks with
probability at least `p_0 > 0`, whatever the past. So the probability of no meeting is at most
`sum over k of (1 - p_0)^k * Pr(fewer than k+1 attempts fit into t ticks | the first k failed)`,
and it suffices that the time between attempts has tail `O(1/sqrt(s))`, with
`O(sqrt((1 + ln h)/s))` for the first. Three facts give this.

1. *The walk returns.* A simple random walk started at distance `j` from 0 has not reached 0
   after `N` steps with probability `O(j / sqrt(N))`; after the burn-in of Lemma 4(a) the walk
   is at distance `O(sqrt(ln h))` in mean.
2. *The walk is not too lazy.* The wait between two steps is at most
   `2 + v_2(J) + (a geometric variable)` when `J != 0`, because the next disagreement of
   parities occurs after `v_2((3^J - 1) u + g)` ticks and `u` is uniform in the 2-adic integers
   given the past; at `J = 0` the wait is `v_2(g) <= log2 q`. Along a simple random walk
   `sum of v_2(J_k)` over `N` steps has mean `O(N)` and variance `O(N^{3/2})`, so `N` steps take
   `O(N)` ticks except with probability `O(1/sqrt(N))`.
3. *`q` is small when the walk is near 0.* From Lemma 4(a) by conditioning `s ~ ln A` ticks
   back: `E[(q_s + 4)^{1/2}; J_s <= a] = O((a + 1)/sqrt(s))`, hence
   `Pr(J_s <= 1, q_s > A) = O(1/sqrt(A s))`, and a positive fraction of the visits near 0 are
   attempts.

None of the three is deep. The outline is kept as it was written; the proof is Theorem 3
below, which goes by the same three facts in a slightly different order (Lemma 8 is fact
1 with fact 2 built in, Lemma 9 is fact 3). ∎

*Note (December 2026).* Petojević and Tamura, arXiv:2611.39424v1, prove this claim:
their Theorem 13.19 gives `f_n(c) <= min{1, C sqrt( (1 + log(2 + |c|))/(n + 1) )}` for the
proportion `f_n(c)` of residues modulo `2^n` for which `n` and `n + c` have not met in the
sense used here (same value at the same tick with the same number of odd steps), with an
effectively computable constant that is not evaluated. Their chain
`T^n(beta + c) = 3^{k_n} T^n(beta) + B_n` is the chain `(J, g)` of this note, and their
proof has the three facts of the outline: the level is a martingale whose changes are fair
signs and it returns to 0 from level `k` within `n` steps except with probability about
`|k|/sqrt(n)` (their Lemma 13.18); the holding times are controlled through
`v_2(3^{|k|} - 1)` (their Lemma 11.5); a fractional moment of the displacement contracts
(their Lemmas 11.7 and 13.5, with the exponent 1/10 where Lemma 4(a) here has 1/2). They
attribute the `3n + 1` case to an earlier preprint of D. Leen, which I could not read. A
reader working for this repository checked the chain of implications of the proof of
Theorem 13.19 by hand and found no gap; the certified numerical constants of the
intermediate lemmas were not rechecked. Their lower bound `sqrt(2/(pi (n + 1)))`
(Proposition 12.3) is Theorem 1 here. So the pair estimate of the handoff's Step 1 can be
taken from that paper, subject to its not being refereed yet.

## A complete proof that pairs meet, uniformly in the shift

This part proves in full a statement that is weaker than Proposition 5 (it has no rate)
but is uniform in the shift in the way the applications need: Theorem 2 below, and its
Corollary 3, which is the statement (PE) of `notes/window-mixing.md`. The mechanism is
that of Petojević and Tamura (arXiv:2611.39424v1, Lemmas 11.5 to 11.9 and Propositions
11.10 and 12.1), which I read: a fractional moment that contracts, a bound for it at the
moments when the walk is back at level 1, a finite set from which a meeting can be
forced, and a martingale argument. It is written here in the coordinate `q` of Lemma 4.
With `q` the inequality (Q) below holds in every state with a multiplier that depends on
the bit only, which shortens the case distinctions; the constants of this proof are
`C_* < 801` and `A_0 = 2.95 * 10^6`. Every step below was derived again and the finite ones
are tested in `src/check_handoff.py` (N28). The result is theirs.

"Almost every start" is meant throughout: `f_t(c) -> 0` says that the starts `n` for which
`n` and `n + c` never meet are a set of residues modulo `2^t` whose proportion tends to 0.
It says nothing about a given pair of integers. The pair `(1, 2)` never meets: the two
orbits are `1, 2, 1, 2, ...` and `2, 1, 2, 1, ...`.

**Conventions.** By Lemma 1 the pair `(J, g)` is a Markov chain `X_s = (J_s, g_s)` driven by
independent fair bits, the parities of `u`. In this part the chain is run from an
arbitrary state `x = (J, g)`, `J >= 0`, `g` an integer, with an infinite sequence of fair
bits; `P_x` and `E_x` refer to it, and `F_s` is generated by the first `s` bits. The state
`(0, 0)` is absorbing; the chain is *absorbed* when it reaches it. For the pair
`(n, n + c)` with `n` uniform on a full system of residues modulo `2^t`, the first `t`
ticks are the chain started at `(0, c)`, so the proportion `f_t(c)` of the residues for
which `n` and `n + c` have not met within `t` ticks is

    f_t(c)  =  P_{(0, c)}( X_t != (0, 0) ).

A tick is a *change* if `J` changes; by Lemma 2 this is so exactly when `g` is odd, and at
the changes `J` moves like the absolute value of a simple symmetric random walk: from
`J >= 1` it goes to `J + 1` if `u` is even and to `J - 1` if `u` is odd, and from 0 it goes
to 1. The *multiplier* of a tick is `a = 1/2` if `u` is even and `a = 3/2` if `u` is odd. As
in Lemma 4, `q = |g|/3^J`.

    (Q)    In every state, the next state has    q'  <=  a q + 1/2.

*Proof.* Row 1 of Lemma 1: `q' = q/2`. Row 2: `q' <= (3|g| + 3^J - 1)/(2 * 3^J) <= 3q/2 + 1/2`.
Row 3: `q' <= (3|g| + 1)/(2 * 3^{J+1}) <= q/2 + 1/6`. Row 4:
`q' <= (|g| + 3^{J-1})/(2 * 3^{J-1}) = 3q/2 + 1/2`. Row 5: `q' <= (3|g| + 1)/6 <= q/2 + 1/6`,
which is less than `a q + 1/2` for the `a = 3/2` of that row. ∎

## Lemma 5 (the wait for the next change)

For `J >= 1` let `t_J` be the exponent of 2 in `3^J - 1`. Then `t_J = 1` for odd `J` and
`t_J = 2 + v_2(J)` for even `J`, and `sum_{k=2}^{H-1} (t_k + 2) <= 4.5 H` for `H >= 3`.

Let the chain be in a state with `J >= 1`, and let `w` be the number of ticks up to and
including the next change (the *wait*). Let `nu = v_2(g)` (infinite for `g = 0`). If
`nu < t_J`, then `w = nu + 1`. If `nu >= t_J`, then `w = t_J + G`, where `P(G = m) = 2^{-m}` for
`m >= 1`. In both cases `E[w] <= t_J + 2`. In a state with `J = 0` and `g != 0`,
`w = v_2(g) + 1`.

*Proof.* If `J` is odd, `3^J = 3 mod 8` and `t_J = 1`. If `J = 2^e j` with `j` odd and
`e >= 1`, then `3^J - 1 = (3^j - 1) prod_{i < e} (3^{2^i j} + 1)`; the first factor has the
exponent 1, the factor with `i = 0` the exponent 2 (`3^j + 1 = 4 mod 8`), and the others
the exponent 1 (`3^{even} + 1 = 2 mod 8`). So `t_J = e + 2`. Hence
`t_k = 1 + 1[k even] + v_2(k)`, and with `sum_{k <= m} v_2(k) <= m`,
`sum_{k=2}^{H-1} (t_k + 2) <= 3 (H - 2) + (H - 1)/2 + (H - 1) <= 4.5 H`.

While `g` is even, `J` does not change and `g` becomes `g/2` (`u` even) or
`(3g + 1 - 3^J)/2` (`u` odd). If `1 <= nu < t_J`, both have the exponent `nu - 1`. If
`nu > t_J`, the first has `nu - 1 >= t_J` and the second has exactly `t_J - 1`. If `nu = t_J`,
the first has `t_J - 1`, and the second has at least `t_J`, because `3g` and `1 - 3^J` have the
same exponent `t_J`. So from an exponent `nu >= t_J` each tick leads to the exponent `t_J - 1`
with probability `1/2` and otherwise to an exponent `>= t_J` again; from the exponent
`t_J - 1` there are `t_J - 1` ticks until `g` is odd, and the next tick is the change. For
`J = 0` and even `g != 0` the two values are `g/2` and `3g/2`. ∎

## Lemma 6 (the drift of `q^{1/2}`)

Let `phi = (2^{-1/2} + (3/2)^{1/2})/2 = 0.96592...`. From every state `x`,

    E_x[ q_1^{1/2} ]  <=  phi q_0^{1/2} + 1,        E_x[ q_s^{1/2} ]  <=  phi^s q_0^{1/2} + 1/(1 - phi)    for all s.

With `Q_0 = (2/(1 - phi))^2`: from every state and for every `n`, almost surely there is
an `s >= n` with `q_s <= Q_0`.

*Proof.* By (Q), `q_1^{1/2} <= a^{1/2} q_0^{1/2} + 1`, and `a` is `1/2` or `3/2` with probability
`1/2` each. The second inequality follows by induction. Let `V_s = q_s^{1/2}` and
`rho = inf{ s >= n : V_s <= 2/(1 - phi) }`. When `V_s > 2/(1 - phi)`,
`E[ V_{s+1} | F_s ] <= phi V_s + 1 <= V_s - 1`. So `V_{s ∧ rho} + (s ∧ rho - n)`, `s >= n`, is a
nonnegative supermartingale, `E[ s ∧ rho - n ] <= E V_n < infinity` for all `s`, and
`rho` is finite almost surely. ∎

## Lemma 7 (`q` when the walk is back at level 1)

Let `r = 9/10` and `C_* = 1 + sum_{k >= 2} 2 (k - 1) r^{k-1} (t_k + 2)`; the series converges,
and `800 < C_* < 801`. Let the chain start in a state with `J_0 >= 2`, and let `tau` be the first
`s` with `J_s = 1`. Then `tau` is finite almost surely, and

    E[ q_tau^{1/2} ]  <=  r^{J_0 - 1} q_0^{1/2} + C_*.

*Proof.* The levels at the successive changes are a simple symmetric random walk as long
as they are `>= 1`, so they reach 1, and every wait is finite by Lemma 5. Let `a_i` be the
multiplier of the tick from `X_{i-1}` to `X_i`, and `Pi_{j,n} = a_{j+1} ... a_n`
(`Pi_{n,n} = 1`). By (Q) and induction `q_n <= Pi_{0,n} q_0 + (1/2) sum_{j=1}^{n} Pi_{j,n}`, so

    q_tau^{1/2}  <=  Pi_{0,tau}^{1/2} q_0^{1/2}  +  sum_{j=1}^{tau} Pi_{j,tau}^{1/2}.

Fix `j >= 0` and put `Z_n = Pi_{j,n}^{1/2} r^{J_n - 1}` for `n >= j`. Let `n < tau`, so that
`J_n >= 2`. If `g_n` is even, `J_{n+1} = J_n` and `E[ Z_{n+1} | F_n ] = phi Z_n`. If `g_n` is odd,
the tick is a change: with probability `1/2` each, `a = 1/2` and `J` rises, or `a = 3/2` and
`J` falls, so

    E[ Z_{n+1} | F_n ]  =  ( 2^{-1/2} r + (3/2)^{1/2} r^{-1} ) Z_n / 2  <=  Z_n,

because `(2^{-1/2} * 0.9 + (3/2)^{1/2}/0.9)/2 = 0.9986...`. So `Z_{n ∧ tau}`, `n >= j`, is a
nonnegative supermartingale on the event `j <= tau`, which is in `F_j`. As `J_tau = 1`,
Fatou's lemma gives `E[ Pi_{j,tau}^{1/2} ; j <= tau ] <= E[ r^{J_j - 1} ; j <= tau ]`. Hence

    E[ q_tau^{1/2} ]  <=  r^{J_0 - 1} q_0^{1/2}  +  E sum_{j=1}^{tau} r^{J_j - 1}.

The term `j = tau` is 1. For `k >= 2` let `N_k` be the number of `j < tau` with `J_j = k`.
These `j` make up the waits of the visits of the walk to the level `k` before it reaches
1. The expected number of these visits is `2 min(J_0 - 1, k - 1) <= 2 (k - 1)`: it is finite,
because from `k` the walk reaches 1 before it returns to `k` with the probability
`1/(2 (k - 1)) > 0`; as a function `eta` of the starting level it is linear on `[1, k]` with
`eta(1) = 0`, constant on `[k, infinity)`, and `eta(k) = 1 + (eta(k-1) + eta(k+1))/2`, which
gives `eta(k) = 2 (k - 1)`. Whether a
visit takes place is known at its start, and given the past at its start its wait has
a mean of at most `t_k + 2` (Lemma 5). So `E N_k <= 2 (k - 1)(t_k + 2)`. ∎

## Proposition 6 (absorption: for every shift, almost every start meets)

From every state the chain is absorbed almost surely. In particular `f_t(c) -> 0` as
`t -> infinity`, for every `c`.

*Proof.* Let `p(x)` be the probability of absorption from `x`. For `A > 0` let `F(A)` be the
set of the states with `J <= 1` and `q <= A`; it is finite, since `|g| <= 3A`. By
Lemma 4 (b) every state in `F(A)` has a word of parities that leads to `(0, 0)`, so
`delta(A) = min_{F(A)} p > 0`.

Let `Q_0` be as in Lemma 6 and `A_0 = 4 (Q_0^{1/2} + C_*)^2`. Claim: `p(x) >= delta(A_0)/2` for
every state `x` with `q(x) <= Q_0`, whatever its level. If `J(x) <= 1`, `x` is in `F(A_0)`,
because `Q_0 <= A_0`. If `J(x) >= 2`, Lemma 7 and Markov's inequality give
`P_x( q_tau > A_0 ) <= (Q_0^{1/2} + C_*)/A_0^{1/2} = 1/2`; so `X_tau` is in `F(A_0)` with
probability at least `1/2`, and the claim follows from the strong Markov property.

By the Markov property `p(X_n)` is the conditional probability of absorption given `F_n`,
so it converges almost surely to 1 on the event of absorption and to 0 on its
complement. By Lemma 6, almost surely `q(X_n) <= Q_0` for arbitrarily large `n`, and then
`p(X_n) >= delta(A_0)/2`. So the complement has probability 0. ∎

## Theorem 2 (pairs meet, uniformly in the shift)

For every `eps` in `(0, 1)` there are `L` and `t_*` such that

    f_t(c)  <=  eps        for all integers c != 0 and all t >= L log2(2 + |c|) + t_*.

*Proof.* Start the chain at `(0, c)`; `q_0 = |c|`. Each of the five steps fails with
probability at most `eps/5`.

*The first `s_1` ticks.* Let `s_1 = ceil( 11 log2(2 + |c|) )`. Since `phi^{11} < 2^{-1/2}`,
`phi^{s_1} |c|^{1/2} <= 1`, and by Lemma 6 `E[ q_{s_1}^{1/2} ] <= K_1 = 1 + 1/(1 - phi)`. So
`q_{s_1} <= A_1 = (5 K_1/eps)^2` except with probability `eps/5`. The signed difference of
the numbers of odd steps of the two orbits has increments in `{-1, 0, 1}` with
conditional mean 0 (Lemma 2), so its square has the mean at most `s_1` after `s_1` ticks;
`J` is its absolute value. So `J_{s_1} <= J^* = ceil( (5 s_1/eps)^{1/2} )` except with
probability `eps/5`.

*Back to level 1.* Let `x` be a state with `2 <= J(x) <= J^*` and `q(x) <= A_1`, and let `tau`
be the first time with `J = 1`. Let `H = ceil(10 J^*/eps) + 1`, and let `sigma` be the first
time at which `J` is 1 or `H`. The walk of the levels reaches `H` before 1 with probability
`(J(x) - 1)/(H - 1) <= eps/10`. Before `sigma` it visits each level `k` with `2 <= k <= H - 1` at
most `2 (J(x) - 1)` times in the mean (the bound of the proof of Lemma 7; stopping at `H`
only removes visits), and each visit lasts `t_k + 2` ticks in the mean at most. With
Lemma 5, `E_x[ sigma ] <= 2 J^* * 4.5 H`. So `sigma <= T_1 = ceil(90 J^* H/eps)` except with
probability `eps/10`, and `tau <= T_1` except with probability `eps/5`. By Lemma 7,
`q_tau <= A_2 = ( 5 (A_1^{1/2} + C_*)/eps )^2` except with probability `eps/5`. Note that
`A_1 <= A_2`, so a state with `J <= 1` and `q <= A_1` is in `F(A_2)` as well.

*From a finite set.* `F(A_2)` is finite and depends on `eps` only. By Proposition 6 there
is `n_2` such that from each of its states the chain is absorbed within `n_2` ticks except
with probability `eps/5`.

By the Markov property at the time `s_1` and the strong Markov property at the next time
with `J <= 1` (which is `s_1` itself if `J_{s_1} <= 1`), the chain started at `(0, c)` is
absorbed within `s_1 + T_1 + n_2` ticks except with probability `eps`; and it stays
absorbed. Here `s_1 <= 11 log2(2 + |c|) + 1`, `(J^*)^2 <= 10 s_1/eps + 2`, `H <= 12 J^*/eps`, so
`T_1 <= 10^5 (s_1 + 1)/eps^3`, and `n_2` depends on `eps` only. So `L = 11 (1 + 10^5/eps^3)`
and `t_* = 1 + 2 * 10^5/eps^3 + n_2` serve. ∎

## Corollary 3 (the pair estimate in the form used in `notes/window-mixing.md`)

For every `eps > 0` there are `kappa > 0` and `t_0` such that `f_t(c) <= eps` for all
`t >= t_0` and all `c` with `0 < |c| <= 2^{kappa t}`. (Here `t_0` is a number that depends on
`eps`, as in the statement (PE) of `notes/window-mixing.md`; it is not the `t_J` of Lemma 5.)

*Proof.* For `eps >= 1` there is nothing to prove. With `L` and `t_*` from Theorem 2 let
`kappa = 1/(2L)`. For `|c| <= 2^{kappa t}`, `log2(2 + |c|) <= kappa t + 2`, so
`L log2(2 + |c|) + t_* <= t/2 + 2L + t_* <= t` as soon as `t >= t_0 = 4L + 2 t_*`. ∎

Theorem 2 gives no rate: `n_2(eps)` comes from Proposition 6, which is not quantitative.
The rate `sqrt( (1 + log |c|)/t )` of Proposition 5 is proved in the next part by counting
the attempts to meet. Measured on the chain itself (N28, 500 runs): the proportion
not absorbed after 100, 400 and 1600 ticks is `0.48, 0.38, 0.26` for `c = 1`,
`0.95, 0.69, 0.43` for `c = 10^6` and `1.00, 0.78, 0.53` for `c = 10^12`.

## The rate

The lemmas above also give the rate of Proposition 5, by counting the attempts to meet.
This is Theorem 13.19 of Petojević and Tamura; the proof here uses only (Q), Lemmas 2,
4 (b), 5, 6 and 7, and the count of visits in the proof of Lemma 7. It does not use
Proposition 6, and it proves Proposition 6 and Theorem 2 again. This part was reviewed
once (see the last section).

## Lemma 8 (the way back to level 1)

Let the chain start in a state with `J_0 = j >= 2`, and let `tau` be the first time with
`J = 1`. Then for every real `z > 0`

    P( tau > z )  <=  9 (j - 1) / sqrt(z).

*Proof.* If `j - 1 >= sqrt(z)/3` or `z < 36`, the right side is at least 1. Otherwise let
`H = ceil(sqrt(z)/3) + 1`; then `H > j` and `H >= 3`. Let `sigma` be the first time at which `J`
is 1 or `H`. The walk of the levels reaches `H` before 1 with probability
`(j - 1)/(H - 1) <= 3 (j - 1)/sqrt(z)`. Before `sigma` it visits each level `k` with
`2 <= k <= H - 1` at most `2 (j - 1)` times in the mean (as in the proof of Lemma 7; stopping
at `H` only removes visits), and a visit to `k` lasts `t_k + 2` ticks in the mean at most.
With Lemma 5, `E[sigma] <= 2 (j - 1) * 4.5 H <= 9 (j - 1)(sqrt(z)/3 + 2)`, so
`P( sigma > z ) <= 3 (j - 1)/sqrt(z) + 18 (j - 1)/z <= 6 (j - 1)/sqrt(z)`, because `z >= 36`. If
`tau > z`, then the walk reaches `H` before 1 or `sigma > z`. ∎

## Lemma 9 (the time to a finite set)

Call a time `s` *low* if `J_s <= 1`. Let `C_e = (2 + C_*)/2`, `Q_e = 2 C_e/(1 - phi)` and
`A_e = Q_e^2`, and let `T_F` be the first time at which the chain is in the finite set
`F(A_e)` of the states with `J <= 1` and `q <= A_e`. Then for every state `x` and every real
`z > 0`

    P_x( T_F > z )  <=  C_9 ( 1 + J(x) + sqrt( log2(2 + q(x)) ) ) / sqrt(z),        C_9 = 2400.

*Proof.* *From one low time to the next.* Let `ell` be a low time, `U = q_ell^{1/2}`, let
`ell'` be the next low time and `U'` the value of `q^{1/2}` there. Claim:

    E[ U' | F_ell ]  <=  phi U + C_e,        P( ell' - ell > z | F_ell )  <=  7/sqrt(z)    for all z > 0.

If `J_ell = 0`, or `J_ell = 1` and `g_ell` is even, then the level after the next tick is 0 or
1, so `ell' = ell + 1`, and by (Q) the mean of `U'` is at most `phi U + 1`. Let `J_ell = 1` and
`g_ell` be odd. If `u` is odd, the level falls to 0, `ell' = ell + 1` and
`U' <= (3/2)^{1/2} U + 1`. If `u` is even, the level rises to 2, with `q^{1/2} <= 2^{-1/2} U + 1`
there, and `ell'` is the time at which the level is back at 1; by Lemma 7 with `J_0 = 2` the
mean of `U'` is then at most `r (2^{-1/2} U + 1) + C_*`. Together the mean is at most
`( (3/2)^{1/2} + r 2^{-1/2} ) U/2 + (1 + r + C_*)/2`, and
`( (3/2)^{1/2} + 0.9 * 2^{-1/2} )/2 = 0.9306 < phi`. The wait `ell' - ell` is 1 except in the
last case, which has the probability `1/2`; there it is `1 + tau` with the `tau` of Lemma 8
for `j = 2`. So `P( ell' - ell > z | F_ell ) <= min(1, 9/sqrt(z - 1))/2` for `z > 1`, which is at
most `7/sqrt(z)`; for `z <= 1` the bound `7/sqrt(z)` is at least 1.

*From a low time to `F(A_e)`.* Let `ell_0 < ell_1 < ...` be the low times from a low time
`ell_0` on, `U_i` the value of `q^{1/2}` at `ell_i`, and `I` the first `i` with `U_i <= Q_e`; the
chain is in `F(A_e)` at the time `ell_I`. For `i < I`, `U_i > Q_e`, so
`E[ U_{i+1} | F_{ell_i} ] <= phi U_i + C_e <= rho_2 U_i` with `rho_2 = (1 + phi)/2`. The event
`I > i` is in `F_{ell_i}`, so by induction `E[ U_i ; I > i - 1 ] <= rho_2^i U_0`, and hence
`P( I > i ) <= rho_2^i U_0/Q_e`. Let `w_i = (6/pi^2)/(i + 1)^2`; the `w_i` add up to 1. If
`ell_I - ell_0 > z`, then `ell_{i+1} - ell_i > w_i z` for some `i < I`. So

    P( ell_I - ell_0 > z | F_{ell_0} )  <=  sum_{i >= 0} P( I > i ) 7/sqrt(w_i z)  <=  ( 7 pi/sqrt 6 ) U_0 / ( Q_e (1 - rho_2)^2 sqrt(z) )  <=  1.4 U_0/sqrt(z),

because `sum_i (i + 1) rho_2^i = (1 - rho_2)^{-2}`, `Q_e (1 - rho_2)^2 = C_e (1 - phi)/2` and
`C_e > 401`.

*From any state.* Let `x'` be a state and `ell_0` the first low time (0 if `J(x') <= 1`). By
Lemma 8, `P_{x'}( ell_0 > z/2 ) <= 13 max(J(x') - 1, 0)/sqrt(z)`, and by Lemma 7
`E_{x'}[ U_0 ] <= q(x')^{1/2} + C_*`. So

    P_{x'}( T_F > z )  <=  ( 13 J(x') + 2 q(x')^{1/2} + 2 C_* ) / sqrt(z).

*The first ticks.* Let `x` be a state and `s_1 = ceil( 11 log2(2 + q(x)) )`. As in the proof
of Theorem 2, `phi^{s_1} q(x)^{1/2} <= 1` and `E_x[ q_{s_1}^{1/2} ] <= K_1`. The square of the
level minus the number of the changes is a martingale (at a change the level moves from
`J >= 1` to `J + 1` or `J - 1` with probability `1/2` each, and from 0 to 1), so
`E_x[ J_{s_1}^2 ] <= J(x)^2 + s_1` and `E_x[ J_{s_1} ] <= J(x) + sqrt(s_1)`. If `z < 2 s_1`, the
right side of the lemma is at least 1, because `s_1 <= 12 log2(2 + q(x))`. If `z >= 2 s_1`, the
Markov property at the time `s_1` and the bound for `P_{x'}` with `z - s_1 >= z/2` in the
place of `z` give

    P_x( T_F > z )  <=  sqrt 2 ( 13 ( J(x) + sqrt(s_1) ) + 2 K_1 + 2 C_* ) / sqrt(z),

and `sqrt(s_1) <= 3.5 sqrt( log2(2 + q(x)) )`, `K_1 < 31`, `C_* < 801`. ∎

## Theorem 3 (the pair estimate, with its rate)

There is an absolute constant `C` such that for every state `x` and every integer `t >= 1`

    P_x( the chain is not absorbed within t ticks )  <=  C ( 1 + J(x) + sqrt( log2(2 + q(x)) ) ) / sqrt(t).

In particular, with `C_3 = sqrt(2) C`, for all integers `c != 0` and all `t >= 1`,

    f_t(c)  <=  C_3 sqrt( (1 + log2(2 + |c|)) / t ).

*Proof.* `F(A_e)` is finite, so by Lemma 4 (b) there is `n_A` such that every state of
`F(A_e)` has a word of at most `n_A` parities that leads to `(0, 0)`; let `p_A = 2^{-n_A}`.
Define times `S_1 <= S_2 <= ...` as follows. `S_1 = T_F`. If the chain is not absorbed at the
time `S_i + n_A`, `S_{i+1}` is the first time `>= S_i + n_A` at which the chain is in
`F(A_e)`; otherwise the construction stops, and `R = i` is the number of the rounds. Given
`F_{S_i}`, the chain is absorbed by the time `S_i + n_A` with probability at least `p_A`, so
`P( R > k ) <= (1 - p_A)^k`. By (Q), `q + 1` grows by a factor of at most `3/2` in a tick, and
`J` grows by at most 1. So at the time `S_i + n_A` the state has `J <= 1 + n_A` and
`q <= (3/2)^{n_A} (A_e + 1)`, and by Lemma 9, on the event `R > i`,

    P( S_{i+1} - S_i - n_A > z | F_{S_i + n_A} )  <=  C_10/sqrt(z),        C_10 = C_9 ( 2 + n_A + sqrt( log2( 2 + (3/2)^{n_A} (A_e + 1) ) ) ).

The chain is absorbed by the time `S_1 + R n_A + sum_{1 <= i < R} (S_{i+1} - S_i - n_A)`. If this
exceeds `t`, one of the three terms exceeds `t/3`. The first: Lemma 9. The second:
`P( R n_A > t/3 ) <= (1 - p_A)^{t/(3 n_A) - 1}`, which is at most a constant over `sqrt(t)`. The
third, with the `w_i` of the proof of Lemma 9, and because the event `R > i` is known at the
time `S_i + n_A`:

    sum_{i >= 1} P( R > i,  S_{i+1} - S_i - n_A > w_{i-1} t/3 )  <=  sum_{i >= 1} (1 - p_A)^i C_10 sqrt(3)/sqrt( w_{i-1} t )  <=  3 C_10 / ( p_A^2 sqrt(t) ).

For `x = (0, c)`: `J = 0`, `q = |c|`, the probability on the left is `f_t(c)`, and
`1 + sqrt(a) <= sqrt(2 (1 + a))`. ∎

The constant is not computed: it contains `2^{2 n_A}`, and `n_A` is the length of the longest
shortest meeting word in a set of about `4 * 10^9` states. Measured on the chain (N29, 300
runs each), `sqrt(t) f_t(c)/sqrt(1 + log2(2 + |c|))` is between 1.7 and 7.2 for `|c|` from 1 to
`10^30` and `t = 300, 3000`; for `c = 1` and large `t` it is `11/1.61 = 6.8` (last section).

## Corollary 4 (two closed sets are almost never both in a short window)

Let `N_0 >= 1`, and let `G` and `G'` be disjoint sets of positive integers such that for
every `n >= N_0`, `n` is in `G` exactly when `T(n)` is, and the same for `G'`. (Examples: two
different trees, that is, the starts that reach 1 and the starts whose orbit passes
through a number `a` that does not reach 1, with `N_0 = a + 1`; or a set `G` and its
complement.) Let `W >= 2` and `t >= 1` be integers, let `B` be a block of `2^t` consecutive
integers that are all at least `2^t N_0`, and for `n` in `B` let `p(n)` and `p'(n)` be the proportions of `G`
and of `G'` among the `W` integers `n, n + 1, ..., n + W - 1`. Then

    2^{-t} sum_{n in B} p(n) p'(n)  <=  (1/2) max_{0 < c < W} f_t(c)  <=  (C_3/2) sqrt( (1 + log2(1 + W))/t ).

With `G'` the complement of `G`, `p' = 1 - p`: for every `eps` in `(0, 1/2]` the windows with
`eps < p(n) < 1 - eps` are a proportion of at most `max_{0 < c < W} f_t(c)/eps` of the windows that
begin in `B`. And the windows that contain a member of `G` and a member of `G'` are a
proportion of at most `(W^2/2) max_{0 < c < W} f_t(c)` of them; if `G'` is the complement of
`G`, of at most `(W/2) max_{0 < c < W} f_t(c)`.

*Proof.* If `n` and `n + c` have met within `t` ticks and `n >= 2^t N_0`, `c > 0`, then both are in `G`
or both are outside: up to the tick of the meeting the points of the two orbits are at
least `N_0`, because `T(m) >= m/2`, and from there on the orbits are the same. The same
holds for `G'`. For a fixed `c > 0` and a block `B'` of `2^t` consecutive integers, exactly
`2^t f_t(c)` of the `m` in `B'` have not met `m + c` within `t` ticks. Now `W^2 p(n) p'(n)` is
the number of the pairs `(i, j)` with `0 <= i, j < W`, `n + i` in `G` and `n + j` in `G'`. Such a
pair has `i != j`, the numbers `n + i` and `n + j` have not met within `t` ticks, and of
`(i, j)` and `(j, i)` at most one is such a pair. So the sum over `n` in `B` is at most the
sum, over the `W (W - 1)/2` pairs `i < j`, of the number of the `n` in `B` for which `n + i`
and `n + j` have not met, and that number is `2^t f_t(j - i)` (take `B' = B + i`). For the
last two statements: in the first case `p > eps` and `1 - p > eps`, and one of the two is at
least `1/2`, so `p (1 - p) > eps/2`; a window with a member of both sets has
`p p' >= 1/W^2`, and if `p' = 1 - p` then `p p' >= (W - 1)/W^2`, while the mean of `p p'` is at
most `((W - 1)/(2W)) max f_t(c)`. ∎

Tested exactly on blocks of real orbits (N29), for the orbits through 5, 7 and 17 against
their complements, `t = 10, 11`, `W = 8, 16`: the left side is `0.04` to `0.18`, the bound
`W^{-2} sum_{0 < c < W} (W - c) f_t(c)` of the proof `0.36` to `0.42`, and the middle `0.48` to
`0.49`.

## Corollary 5 (the estimate of the handoff's Step 1)

Let `a_j = a_0 + d j` for `0 <= j < N` be `N >= 16` consecutive terms of a progression of
positive integers with an odd difference `d >= 1`, and let `h >= 1`. Let `r(n)` be the number
of the odd steps of the orbit of `n` before it reaches 1 (infinite if it does not). Then
the number of the `j` with `r(a_j + h) != r(a_j)` is at most

    N f_t(h) + 3 sqrt(N)        with t = floor( (log2 N)/2 ),

and hence at most `C' N sqrt( (1 + ln h)/ln N )` with an absolute constant `C'`. This is the
estimate that Step 1 of the handoff uses, in the form in which the handoff states it.

*Proof.* `2^{2t} <= N`. Cut the indices into runs of `2^t` consecutive ones and a rest of
fewer than `2^t`. In a run the `a_j` go through every residue modulo `2^t` once, because `d`
is odd; so exactly `2^t f_t(h)` of its `j` have `a_j` and `a_j + h` not met within `t` ticks.
At most `2^{t+1}` of the `j` have `a_j <= 2^{t+1}`, because `a_j >= j + 1`. Let `a_j > 2^{t+1}`,
and let `a_j` and `a_j + h` have met at a tick `s <= t`. Up to that tick both orbits are
above 1, because `T(m) >= m/2`; they have made the same number of odd steps, and from there
on they are the same. So `r(a_j) = r(a_j + h)`. The number of the exceptions is therefore at
most `N f_t(h) + 2^t + 2^{t+1}`. For the second form, `t >= (log2 N)/4` for `N >= 16`, and
Theorem 3. ∎

Tested exactly (N29) on six progressions with `N` between 3000 and 6000: for instance
2471 exceptions against the bound 3136 for the integers 1 to 4096 and `h = 1`. Only the cases `h = 1, 2`
are tests at these `N`: in the other three `t <= 6` and `f_t(h) >= 0.98`, so the bound exceeds
`N`.

## Corollary 6 (a closed set of positive density contains long runs; what a block plan needs)

Let `G`, `N_0`, `W`, `t` and `B` be as in Corollary 4, and let `Phi_W = max_{0 < c < W} f_t(c)`.

(a) The number of the `n` in `B` for which all of `n, n + 1, ..., n + W - 1` are in `G` is at
least

    #(G cap B)  -  (W - 1) ( 2^t Phi_W + 1/2 ).

(b) If among the integers of `B` and the next `W - 1` there are no `W` consecutive ones that
are all in `G`, then `#(G cap B) <= (W - 1)(2^t Phi_W + 1/2)`.

(c) If every `W` consecutive integers among those of `B` and the next `W - 1` contain a
member of `G`, then at most `(W - 1)(2^t Phi_W + 1/2)` integers of `B` are outside `G`.

(d) Let `G` be the set of the positive integers that reach 1. Suppose that there are
integers `W(t) >= 2` with `W(t) sqrt( log2 W(t)/t ) -> 0` (for instance a constant) such that
for every large `t`, every `W(t)` consecutive integers between `2^t` and `2^{t+1} + W(t)`
contain one that reaches 1. Then the integers that do not reach 1 have natural density 0.
If moreover every positive `e` with `3 ∤ e` has predecessors (starts whose orbit passes
through `e`) of positive upper density, then every positive integer reaches 1.

*Proof.* (a) Let `m` be the mean of `p(n)` over `n` in `B`, and `p' = 1 - p`. A window with
`1/2 < p < 1` has `1 - p >= 1/W`, so `p <= 1 <= 2W p (1 - p)`; a window with `p <= 1/2` has
`p <= 2 p (1 - p)`. So `m` is at most the proportion of the windows with `p = 1` plus `2W`
times the mean of `p (1 - p)`, which by the proof of Corollary 4 is at most
`(W (W - 1)/2) Phi_W / W^2`. Hence the proportion of the windows with `p = 1` is at least
`m - (W - 1) Phi_W`. And `2^t m = (1/W) sum_{i < W} #(G cap (B + i)) >= #(G cap B) - (W - 1)/2`.
(b) is (a) with no such `n`. (c) is (b) for the complement of `G` in the positive integers,
which satisfies the same hypothesis. (d) By (c) with `N_0 = 1` and `B = [2^t, 2^{t+1})`, and
Theorem 3, the proportion of `B` outside `G` is at most
`W(t) ( C_3 sqrt( (1 + log2(1 + W(t)))/t ) + 2^{-t} )`, which tends to 0; a set whose
proportion in `[2^t, 2^{t+1})` tends to 0 has natural density 0. An orbit that does not reach
1 has a point not divisible by 3: if `u` is its first odd point, `T(u) = (3u + 1)/2` is
`2 (mod 3)`. The predecessors of that point do not reach 1, so they lie in a set of density
0. (For the map `n/2`, `3n + 1` of Mazur's theorem "passes through `e`" means the same for a
number `e = 2 (mod 3)`, since the values that `T` skips, `3m + 1`, are `1 (mod 3)`.) ∎

Remarks.

* *Both trees at once.* Corollary 4 is a statement about two closed sets together: the
  product of their local proportions is small in the mean. At the height `x`, all but a
  small proportion of the windows of a length `W` with `W sqrt(log W) << sqrt(log x)` lie
  in one tree or outside both (in one tree, if the two have density 1 together); this
  does not need the densities to be positive. If the tree of 1 and a second tree both
  had positive density, then by (a) each of the two would contain runs of that length.
  The windows in which both are present in proportions above `eps` are a proportion
  `O( sqrt(log W/log x)/eps )` of all windows (by the statement of Corollary 4 for `G` and
  its complement, since `p' <= 1 - p`; the statement for two sets alone gives `eps^{-2}`).
  With `W = x^{eps'}` the same bound is about `C_3 sqrt(eps')/eps` (Corollary 8, second remark).
* *What a block plan needs.* The handoff's Section 3 has a start that reaches 1 in every
  interval `[A, 4A/3)`. By (d), what would be enough for density one is such a start in
  every block of `W` consecutive integers, with `W` bounded or `W = o( sqrt(log x/log log x) )`
  at the height `x`. Between a block of length `x/3` and a block of that length nothing is
  proved here. With the density one in hand, the handoff's Step 6 would finish: it is
  Corollary 1.2 of Mazur's paper on predecessor sets (from its Theorem 1.1: the
  predecessors of every `e` prime to 3 have positive lower density). I read that paper;
  its elementary part has no error that I could find, and its analytic input is taken
  from an earlier paper of the author, which I read, checking its counting steps and its
  arithmetic but not every estimate (`notes/literature-2026.md`). So, given that theorem, the conjecture
  is equivalent to the statement that the gaps between the starts that reach 1 are
  bounded.
* *What it cannot do.* The corollaries hold for every closed set, and they hold for
  `3n - 1` as well, where three cycles are known: that map is `n -> -T(-n)`, so its pairs
  with the shift `c` are the pairs of `T` with the shift `-c`, and Theorem 3 covers both
  signs (the preprint has this as its Corollary 11.13). So they say how two trees would have to lie, not that there is
  only one. The length `sqrt(log x)` cannot be improved by this argument: by Theorem 1,
  `f_t(c) >= 1/(2 sqrt(t/2))` for odd `c`.
* *Whose it is.* That membership in a closed set agrees for almost every pair `n`, `n + c`
  is in the preprint (Corollary 11.13 states it for the basins of `3n - 1`), and its
  Proposition 12.16 has the equal shares of a closed set in the residue classes modulo
  `d` with the error `log(2 + d)/sqrt(log x)`. Corollaries 4 and 6 are the first statement
  counted over a window. I did not find the statements about runs and about blocks
  there, and I have not searched beyond the papers of `notes/literature-2026.md`.
* *Not effective.* `C_3` is not computed. Measured, `f_t(1)` is `0.61` at `t = 16` and about
  `11/sqrt(t)` for large `t`. So for `W = 2` the bound of part (c) is below 10% of the block
  only from `t` about 12000, and below 1% only from `t` about `1.2 * 10^6` (extrapolated from
  `t <= 65536`).

## Corollary 7 (a dichotomy for the runs, given Mazur's theorem)

Assume Mazur's theorem on predecessor sets (Theorem 1.1 of *Positive lower density of
Collatz predecessors*; see `notes/literature-2026.md` for what was checked of it): for every
positive `a` with `3 ∤ a` there are `c_a > 0` and `X_a` with `#{ x < X : x reaches a } >= c_a X`
for all `X >= X_a`, for the map `n/2`, `3n + 1`. Then exactly one of the following holds.

(i) Every positive integer reaches 1.

(ii) There are `c > 0` and `t_1` such that for every `t >= t_1` at least `c 2^t` of the `n` in
`[2^t, 2^{t+1})` begin a run `n, n + 1, ..., n + W_t - 1` of `W_t = ceil( c sqrt( t/log2 t ) )`
consecutive integers none of which reaches 1.

*Proof.* (ii) excludes (i). Suppose that (i) fails, and let `E` be the set of the positive
integers that do not reach 1. Then `E` is not empty, and for every `n >= 1`, `n` is in `E`
exactly when `T(n)` is. An orbit that does not reach 1 passes through
`a = T(u) = (3u + 1)/2 ≡ 2 (mod 3)`, where `u` is its first odd point; for such `a`, reaching
`a` means the same for `T` and for `n/2`, `3n + 1` (the values that `T` skips are of the form
`3m + 1`). `a` does not reach 1, and `E` contains every start that reaches `a`. So `#(E cap [1, X)) >= c_a X` for `X >= X_a`.

*Every dyadic block has a positive share.* Let `b_s = #(E cap [2^s, 2^{s+1}))`. Doubling maps
`E cap [2^s, 2^{s+1})` into `E cap [2^{s+1}, 2^{s+2})` injectively, so `b_s` does not decrease. Let
`k = ceil( log2(2/c_a) )`. For `2^{t+1} >= X_a` we have `sum_{s <= t} b_s >= c_a 2^{t+1}` and
`sum_{s <= t-k} b_s < 2^{t-k+1} <= (c_a/2) 2^{t+1}`, so `k b_t >= sum_{t-k < s <= t} b_s >= c_a 2^t`.

*Runs.* Corollary 6 (a) for `E`, with `N_0 = 1`, `B = [2^t, 2^{t+1})` and `W = W_t` (at least 2
for large `t`), gives at least `b_t - (W - 1)(2^t Phi_W + 1/2)` starts of runs of `W` members of
`E` in `B`, and by Theorem 3, `Phi_W <= C_3 sqrt( (1 + log2(1 + W))/t )`. For large `t`,
`1 + log2(1 + W_t) <= log2 t`, so `(W_t - 1) Phi_W <= c C_3`. With `c = c_a/(4 k (C_3 + 1))` the
number is at least `(c_a/k) 2^t - (c_a/(4k)) 2^t - W_t/2 >= (c_a/(2k)) 2^t >= c 2^t` for large `t`. ∎

Remarks.

* *What it adds, and what it does not.* By Corollary 4 with `G'` the complement, all but a
  proportion `O(c C_3)` of the windows of length `W_t` are of one kind, and the number of
  runs in (ii) is the number of the members of `E` in the block up to `O( W_t Phi_W 2^t )`.
  So (ii) is Mazur's Corollary 1.2 (positive lower density of `E` unless `E` is empty)
  written in terms of runs. The content added here is the runs: by Mazur a counterexample
  is not a sparse set, and by Corollary 6 (a) its members then start runs of length about
  `c sqrt(log x/log log x)` at a positive proportion of the integers, at every scale `x`. The conjecture is equivalent to: for every `c > 0` there are arbitrarily
  large `t` for which fewer than `c 2^t` of the `n` in `[2^t, 2^{t+1})` begin such a run.
* *Nothing decides between (i) and (ii).* Both sides are about heights where nothing can be
  computed: `c_a` is bounded explicitly only through Lemma A of
  `notes/predecessor-constant.md`, given the log-time paper's Section 8, and that bound is
  below `exp(-a^{1/6})` for an `a > 2^71`; `X_a` is not made explicit, `C_3` is not computed, and every integer below `2^71` reaches
  1. For the map `3n - 1`, whose cycles through 5 and 17 avoid 1, the analogue of (i) is
  false; if the analogue of Mazur's theorem holds there (not checked), it is in case (ii).
  Measured (`src/basins_3nm1.py`): among random `n` in `[2^t, 2^{t+1})`,
  the proportion for which `n, ..., n + 7` all miss the basin of 1 under `3n - 1` is 0.33,
  0.45, 0.54, 0.60 for `t = 32, 128, 512, 2048` (1000 to 20000 samples), rising towards the
  share of the other two basins (measured: about 0.67; their densities are not known); the
  proportion of the `n` for which `n` and `n + 1` lie in different basins is 0.33, 0.22,
  0.13, 0.08. (An independent program of the second review, with other seeds and larger
  samples, gave 0.327, 0.449, 0.539, 0.603 and 0.324, 0.221, 0.132, 0.077, and 0.639 and
  0.039 at `t = 8192`.) So the second case is not absurd in itself, and, if that analogue of
  Mazur's theorem holds, an argument that holds for both maps cannot exclude it.

## Corollary 8 (both kinds of start in every window of relative length `(log x)^{-0.0375}`)

Assume the Diophantine condition D(nu) of `notes/window-mixing.md` (by Rhin's estimate, as
quoted there, it holds with `nu = 13.3`), and let `0 < eta < 1/(2 nu)` (`1/(2 nu) = 0.0375...`).

(a) Let `G` be an invariant set of odd integers (`N` in `G` exactly when `Syr(N)` is) with
`d(G) > 0`. Then there is `X_0` such that for every real `X >= X_0` the interval
`[X, X + X (log X)^{-eta})` contains a member of `G`.

(b) Given Mazur's theorem on convergence in logarithmic time (the starts that reach 1 have
positive lower density), every interval `[X, X + X (log X)^{-eta})` with `X >= X_0` contains
an odd start that reaches 1.

(c) Given also Mazur's theorem on predecessor sets: either every positive integer reaches 1,
or for every `X >= X_0` the interval `[X, X + X (log X)^{-eta})` contains an odd start that
reaches 1 and an odd start that does not.

*Proof.* (a) Choose `eta'` with `eta < eta' < 1/(2 nu)`. By Theorem 43 of
`notes/window-mixing.md`, `|d_G([0, 2^B)) - d(G)| <= C B^{-eta'}` for real `B >= B_0`; with
`x = 2^B` and the number of odd integers in `[0, x)` between `(x - 1)/2` and `(x + 1)/2`, this
gives `|#(G ∩ [0, x)) - d(G) x/2| <= C' x (log x)^{-eta'}` for large `x`. Let `H = X (log X)^{-eta}`.
Then `#(G ∩ [X, X + H)) >= d(G) H/2 - 2 C' (X + H) (log X)^{-eta'}`, which is positive for
large `X` because `eta < eta'` and `H <= X`. (b) The odd starts that reach 1 form an invariant
set `G_1`. A start `2^j m` with `m` odd reaches 1 exactly when `m` does, so the density of
all starts that reach 1 is `d(G_1) (1/2)(1 + 1/2 + 1/4 + ...) = d(G_1)`, and it is positive
by Mazur's theorem. Apply (a). (c) If some integer does not reach 1, let `E` be the set of
all positive integers that do not reach 1 and `G_E` the set of its odd members. `G_E` is
invariant, and `E` is the disjoint union of the sets `2^j G_E`. The orbit of a member of `E`
passes through a point `e ≡ 2 (mod 3)` (proof of Corollary 7), and every start that reaches
`e` is in `E`. So by Mazur's predecessor theorem `E` has positive lower density, and by the
computation in (b) its density is `d(G_E)`; hence `d(G_E) > 0`. Apply (a) to `G_1` and to
`G_E`. (Mazur's predecessor theorem includes `a = 1`, so (b) and (c) need only that theorem;
it rests on the log-time paper in any case.) ∎

Remarks.

* *Against the handoff.* The handoff's Section 3 has a predecessor of `f` in every
  `[A, 4A/3)` with `A >= 64 f`, by a construction that works for every target `f`; for the
  target 1 alone this is trivial (`2^j`, `5 * 2^{j-2}`, `3 * 2^{j-1}`, `7 * 2^{j-2}`, `2^{j+1}` have
  consecutive ratios at most `5/4`). (b) replaces the relative length `1/3` by
  `(log X)^{-0.0375}`, for large `X` only and with a threshold that is not computed.
  What Corollary 6 (d) needs is a start that reaches 1 in every window of length
  `o( sqrt(log X/log log X) )`. Between `X (log X)^{-0.0375}` and `sqrt(log X)` nothing is
  proved here.
* *Against the verification.* Every integer below `2^71` reaches 1, so every number
  `2^j m` with `2^70 <= m < 2^71` does, and these numbers leave relative gaps of at most
  `2^{-70}`: every `[X, X (1 + 2^{-70}))` with `X >= 2^70` contains a start that reaches 1, with
  no threshold. (b) is better than this only where `(log X)^{-eta} < 2^{-70}`, that is for
  `log X > 2^{70/eta}`, more than `2^{1862}` for every admissible `eta`. Its content is
  asymptotic; the substance is (c), which also applies to the starts that do not reach 1,
  for which nothing like the trivial witness exists.
* *What a second kind would look like.* If a positive integer does not reach 1, then at
  every large height `x` the starts that reach 1 and those that do not are both present in
  every window of length `x (log x)^{-0.0375}` ((c)), in proportions within `o(1)` of their
  densities; outside a proportion `O( C_3 sqrt(eps')/eps )` of the windows of length
  `x^{eps'}`, one of the two kinds fills more than `1 - eps` of the window (Corollary 4 with
  `W = x^{eps'}`: `max_{c < W} f_t(c)` is at most `C_3 sqrt( (1 + log2(1 + W))/t )`, about
  `C_3 sqrt(eps')` for a block of `2^t` integers at the height `x = 2^{t+1}`; this says
  something only for `eps' < (eps/C_3)^2`); and runs of one kind of length about
  `c sqrt(log x/log log x)` start at a positive proportion of the integers (Corollary 7 for
  the starts that do not reach 1; for those that reach 1 the same proof, with Mazur's lower
  density of the tree of 1 in place of that of a predecessor set). The windows of length
  `x^{eps'}` that are mostly of one kind need not be of one kind throughout: the proved runs
  are much shorter. For `3n - 1` the first two are what the measurements show at the heights
  that can be reached (`src/basins_3nm1.py`; in the second review, 85% of 40 windows of 1024
  integers at `t = 2048` were filled to at least 90% by one kind, with about 40 changes of
  basin in each, against 46% of 100 windows at `t = 128`); nothing here shows that it cannot
  happen for `3n + 1`.
* *The exponent.* `1/(2 nu)` is the limit of the argument of Theorem 43 (remark after
  Theorem 41 of `notes/window-mixing.md`). If the linear independence measure of
  `1, log 2, log 3` is at most 7.616, as a search summary attributes to Rhin (not read),
  (a) to (c) hold with every `eta < 0.0656` (`notes/window-mixing.md`, the remark after
  D(13.3)); if `log2 3` has every irrationality exponent
  above 2, the exponent becomes every number below `1/2`, and `(log x)^{-1/2}` is the limit
  of such arguments. An exponent above that would need either a rate for the density of
  `G` in `[0, x)` that uses more than the relation of Corollary 31 and Lemma 40 (b) of
  `notes/window-mixing.md`, or a bound for the density of `G` in windows that is not derived
  from its density in `[0, x)`.
* *Literature.* The question of Petojević and Tamura (their Problem 14.6) on
  `sup_{1/Lambda <= lambda <= Lambda} |F(lambda x)/(lambda x) - F(x)/x|` is of this kind;
  Theorem 43 bounds it by `O( (log x)^{-eta} )` for fixed `Lambda`, which is a bound, not the
  sharp one they ask for. I have not found (a) to (c) stated in the papers of
  `notes/literature-2026.md`.

## What the simulation adds

`bin/chain t nsamp h` runs the chain exactly (`g` is a 65536-bit integer). For `h = 1`:
`sqrt(t) * Pr(not met by t)` = 10.30, 10.95, 11.04 at `t` = 4096, 16384, 65536, so the constant
in Proposition 5 is about 11 for neighbours against the floor 0.80 of Theorem 1. The ratio is
the mean number of returns of the walk to 0 that are needed before `g = 1` is found at `J = 1`.
Other starts at `t` = 16384: `h = 3`: 14.8; the comparison edges `(n, 3n)` and `(n, 3n+1)`,
started at `(J, g) = (1, 0)` and `(1, 1)`: 13.6 and 8.2.

Among pairs that have not met, `E|J| ~ 0.83 sqrt(t)`. Such a pair has `v ~ 3^J u`; the
trajectory that is ahead by `J` odd steps is also larger by the factor `3^J` and needs about
`3.82 J` further odd steps to come down by it, so the odd-step counts of the two starts differ
by about `4.82 J`. This is the gap `r_high - r_low` of the split windows in
`notes/findings.md`, §3.2.

## How it was checked

* N2 and N3 (in `src/check_handoff.py`): the table of Lemma 1 against direct iteration, and
  the floor of Theorem 1 on full residue systems.
* N28 (same file), for the proof without a rate: the chain against the two orbits on 15872
  pairs; (Q) and the path inequality in exact fractions; the law of the wait in Lemma 5 by
  exact enumeration; `t_J` and its sum; the two numerical inequalities on `phi` and `r` with
  rational bounds for the square roots; `800 < C_* < 801`; the visits of the walk; the drift
  of Lemma 6; steering for `J <= 1`, `|g| <= 400`; the closing arithmetic of Theorem 2 and
  Corollary 3; and a simulation of the conclusion. Ten deliberate errors are detected:
  `1/4` for `1/2` in (Q); `t_J - 1` for `t_J`; `r = 0.85`; the multiplier `5/4` for `3/2`; one
  visit for two; `1 + v_2(J)` for `t_J`; row 2 of the table without `- 3^J`; `4.4 H` for
  `4.5 H`; `phi = 0.9`; `10^3` for `10^5` in the bound of `T_1`. It does not test the
  supermartingale of Lemma 7 or the visits of Lemma 6 to `q <= Q_0`; the reviewer did.
* N29 (same file), for the rate: the constants of Lemma 9; the tail of the way back to
  level 1 and the two claims on consecutive low times by simulation; the order of
  `f_t(c)` by simulation for `|c|` up to `10^30`; and exactly, on real orbits, Corollaries 4,
  5 and 6 (a). Eight deliberate errors are detected. The simulated parts can only show
  that the bounds are not violated at the sizes tried; they do not support the proofs.
  At these sizes `f_t(c)` is close to 1, so most of the exact comparisons are weak: for
  Corollary 5 only the cases `h = 1, 2` can fail, and for Corollary 6 (a) only 3 of the 32
  bounds are positive. (The constant of Lemma 9 was computed with the upper bound 801 for
  `C_*` until the second review pointed out that a lower bound is needed; it now uses 800.)
* A review by an independent reader of the part without a rate (Lemma 1, Lemma 2, Lemma 4
  (b), (Q), Lemmas 5 to 7, Proposition 6, Theorem 2, Corollary 3), with programs of its
  own: no error. It found the case `(1, 0)` missing in the proof of Lemma 4 (b), a
  description of the labels in the Setting that contradicted row 4 of Lemma 1 by a sign,
  the heading "every pair meets" for a statement about almost every start, and five
  smaller points; all are applied.
* A second review, of the rate (Lemmas 8 and 9, Theorem 3, Corollaries 4 to 6, the remarks)
  and of Theorem 62 (d), (e) of `notes/window-mixing.md`, with programs of its own: no
  error in the proofs. It found that the last sentence of Corollary 6 (d) was vacuous as
  stated (a hypothesis about one `e` that does not reach 1 contradicts the other
  hypothesis; the statement is now about every `e` prime to 3, with the missing step in
  the proof), the middle term of Corollary 4 mislabelled in the tested values, an
  over-claim in the remark "Both trees at once" and in the first remark after Corollary 7,
  the growth condition `W = o( sqrt(log x/log log x) )` stated too weakly, and five smaller
  points; all are applied.
* A third review, of Corollaries 7 and 8 and their remarks, with programs of its own: no
  error in the proofs. It found one missing step in the proof of Corollary 8 (c) (Mazur's
  theorem counts all starts, (a) needs the odd ones; the passage is now written out), a
  false "each of the two kinds" for "one of the two kinds", runs claimed for both kinds
  where Corollary 7 gives them for one, a remark that mixed windows mostly of one kind with
  runs of one kind, an over-claim about what a better exponent would need, the sample sizes
  and the limiting share in the `3n - 1` measurements, `C_3` called not effective (it is
  effective, only not computed), a conclusion about `3n - 1` that needs the analogue of
  Mazur's theorem, the handoff's Section 3 misquoted (it is for every target `f` once
  `A >= 64 f`, and trivial for the target 1), and points of wording; all are applied. It
  confirmed the `3n - 1` values with its own faster program.
* `src/basins_3nm1.py`: the basins of `3n - 1` and the run and neighbour statistics quoted
  after Corollary 7.
