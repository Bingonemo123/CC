# The pair chain: an independent derivation of the pair estimate, and its floor

The handoff's Step 1 states that for `N` consecutive terms of a progression of odd difference
and a shift `h >= 1`,

    Pr( r(n+h) != r(n) )  <=  C sqrt( (1 + ln h) / ln N ),

with the proof in `synchronized.md` and `meeting-transfer.md`. Those drafts are not in this
repository. This note rebuilds the statement from scratch as far as could be done with full
rigour, says exactly which part is only outlined, and proves that the order `1/sqrt(ln N)` is
the best that synchronous meeting can give.

Lemmas 1 to 4 and Theorem 1 are **proved**. The upper bound (Proposition 5) is an **outline**
here: its two structural inputs are proved and machine-checked, the probabilistic
bookkeeping is described but not written out. A complete proof of the upper bound, by the
same mechanism, is in a preprint of November 2026 (Petojević and Tamura,
arXiv:2611.39424v1, Theorem 13.19), which was read for this repository; see the note after
Proposition 5.

## Setting

`T(n) = n/2` for even `n`, `(3n+1)/2` for odd `n`. Fix `t` and draw `n` uniformly from `2^t`
consecutive integers (or from `2^t` consecutive terms of a progression of odd difference).
Then the parities `x_0, ..., x_{t-1}` of `n, T(n), ..., T^{t-1}(n)` are independent fair bits:
`n mod 2^t` and the parity word determine each other.

For the pair `(n, n+h)` let, at a given tick, `u` be the trajectory with fewer odd steps so far
(`u` is the trajectory of `n` when the counts are equal), `v` the other, `J >= 0` the difference
of the counts and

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
odd-step counts (`J = |D|`). Read at the ticks where it changes, `D` is a simple symmetric
random walk on the integers started at 0.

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

*Proof.* If `J >= 2`: while `g` is even take `u` even (if `g = 0` take `u` odd once, which makes
`g` nonzero); when `g` is odd take `u` odd, which lowers `J`. If `J = 1`: halve `g` until it is
odd, then take `u` odd, landing on `(0, (g-1)/2)`, a meeting if `g = 1`. If `J = 0` and `g` is
even, halve it. If `J = 0` and `g` is odd, take `u` even to reach `(1, (3g+1)/2)` and repeat the previous step: the next visit to
`J = 0` has `|g|` at most `(3|g| + 3)/4`, which is smaller once `|g| > 3`. The remaining
states are finite: `(0,1) -> (1,2) -> (1,1) -> met`, `(0,-1) -> (1,2)`,
`(0,3) -> (1,-4) -> (1,-2) -> (1,-1) -> (0,-1)`, `(0,-3) -> (1,-4)`, and `(0, ±2)` halves. ∎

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

None of the three is deep, but the write-up with constants has not been done here. ∎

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
