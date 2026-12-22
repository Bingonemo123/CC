# The plateau handoff, compared with this repository

**Status.** This note is mostly a comparison. Its two additions are elementary: a backward
sieve on a sole missing start, and the exponent 0.9500 in place of 0.9667 in the handoff's
Section 6. A quick search did not find either in the literature, but I would not call them
new. It covers the handoff
*Collatz research handoff: Can an incomplete block stay unchanged forever?* (22 December 2026).
That handoff freezes a block `B = [a, b]` and a budget `R` of odd steps. It asks whether the
count of starts that reach 1 within `R` odd steps must grow when `R` is raised.

* `src/check_plateau.py` recomputes its worked examples and constants. All of them are
  correct:
  * the depths of the odd starts 1 to 23;
  * the counts 1, 1, 1, 1, 1, 2, 3 on `[7, 9]`;
  * on `[25, 28]`: `r(25) = 7` and `r(27) = 41`, and the next odd states 19 (depth 6) and
    41 (depth 40);
  * the size test `85.12 < 100`.
* I checked its Sections 2 and 6 by hand and found them correct.
* The comparison below is mine and has not been reviewed.

## Section by section

* **§1, the gain identity.** `G(C) = sum_{n in U} I(x_C(n), R)` is exact. "Every incomplete
  block eventually gains" is equivalent to the conjecture, as the handoff says. The closest
  thing here is the block counts of the first handoff (`src/check_handoff.py`).

* **§2, the ceiling on halvings.** Correct. It needs a lower bound on the halving rate of the
  missing paths themselves, and the handoff names that as the obstruction.

* **§3B, the parity-word count.** This is the count of Terras and Everett. It forces a start
  below the certified bound `m` within `t` ticks only when two conditions hold:
  * `t > log2(b/m) / (1 - (log2 3)/2) = 4.82 log2(b/m)`, so that a typical word has few
    enough odd ticks;
  * `2^t <= L <= b`, so that the block holds whole groups of words.

  Together they need `b < m^{log 4 / log 3} = m^{1.262}`, the reciprocal of Korec's exponent
  `log 3/log 4`. Beyond that height
  the count gives nothing. For a block made of windows of length `2^h`, Theorem 22 of
  `notes/window-mixing.md`, which rests on Tao's estimate, is the strong form of this count.
  * Take `2^B (1 + b/2^h) <= m`.
  * Then all but `C_A B^{-A} 2^h` of the odd starts of each window have an iterate below `m`,
    and therefore reach 1 after finitely many further odd steps.
  * This holds at every height, provided the windows are longer than about `2^B b/m`.

  So in a block made of windows of length `2^h >= 2^{B+1} b/m`, at most a share `C_A B^{-A}`
  of the odd starts can stay missing forever. That share is not explicit, because `C_A` is not.

* **§4, "the count stops at one".** This is the wall that "What this does and does not give"
  in `notes/window-mixing.md` describes. Every statement here bounds a share of the starts
  of a window. None of them bounds a single orbit. With `q = 1`, a bound on a share gives
  nothing.

* **§5, keeping the positions.**
  * *Several missing starts.* For a block whose missing starts are known, intersecting the
    tests is a finite computation, and it does better than the count; the block `[25, 26]`
    shows this.
  * *One missing start.* Suppose every positive integer below `b` other than `n` is
    certified. Then `n` is the least integer that has not yet reached 1. If it never does,
    it is the least counterexample, and the handoff's filters are the classical ones:
    * `n` is odd;
    * `n` is not `2 mod 3`;
    * `n` is `3 mod 4`;
    * more generally, `n` lies in a class modulo `2^k` whose first `k` ticks do not bring
      it below itself.

    The share of such classes is 7.4% at `k = 8`, 5.5% at 12, 3.2% at 16 and 2.6% at 20
    (`src/check_plateau.py`). An exact count over the number of odd ticks gives `2.4 * 10^{-4}`
    at `k = 100` and `9 * 10^{-35}` at `k = 2000`. That is `2^{-0.0565 k}`, approaching the
    Cramér rate 0.0500 bits per tick of the walk with steps `log2 3 - 1` and `-1`; this is the
    `c = 0.05` of `notes/first-passage.md`. The classes never run out: the class of `-1`
    survives every `k`. To exclude one particular `n` one has to follow its orbit until it falls below
    `n`. That is verification, which reaches `2^71` at present, not a proof. The handoff's
    "logical check" makes the same point: a theorem for a sole missing start in a singleton
    block is the conjecture.

* **§6, arithmetic restrictions.** Correct.
  * *Exponents.* The repeated-exponent identity gives `C <= v2(|x_p - x_0|) - 1`.
  * *Cycles.* The cycle test `3^p < 2^{A_p} <= (22/7)^p` excludes laps of `p <= 4` odd
    steps. It first fails at `p = 5`, where 256 lies in the interval. Published bounds on
    the length of a cycle go far beyond this.
  * *Paths with no repeated state.* The lemma holds. Such a path visits `[1, Y]` at most
    `O(Y^alpha)` times, with `alpha = (2/3) log2(1 + sqrt 3) = 0.9667`.
    * The bound `B_0` on `sum_j 1/x_j` is therefore absolute.
    * `sum_j 2^{A_j}/3^j <= 3 x_0 e^{B_0/3}`, so `A_j - j log2 3 -> -infinity`.
    * The same count with the power `theta` in place of the square root gives
      `min_theta log2(1 + 3^theta)/(1 + theta) = 0.9654`, at `theta = 0.40`.
    * Applying the count recursively does better. Let `V(Y)` be the number of states of the
      path in `[1, Y]`, and group the states `s <= 2^k` by the number `J` of odd ticks among
      their next `k`.
      * In a group the states have distinct residues modulo `2^k`, so there are at most
        `binom(k, J)` of them.
      * Their images `T^k(s) <= 3^J (s/2^k + 1) <= 2 * 3^J` are distinct states of the path,
        so there are at most `V(2 * 3^J)` of them.

      So `V(2^k) <= sum_J min( binom(k, J), V(2 * 3^J) )`. Induction on `k` closes for every
      `alpha > H(log_3 2) = 0.94996`, where `H` is the binary entropy:
      * the terms with `3^J` below about `2^k` use the hypothesis;
      * the others use the binomial count, whose sum over `J >= k / log2 3` is
        `2^{k H(log_3 2) + o(k)}`.

      Hence `V(Y) = O_alpha(Y^alpha)` for every `alpha > 0.94996`, against 0.9667. The words
      left uncontrolled are those along which `T^k` can exceed the start, so going below this
      exponent needs information about those words. (`src/check_plateau.py` has no part of
      this; the inequality `T^k(n) <= 3^J (n/2^k + 1)` was checked on `2 * 10^5` random
      cases, and the induction numerically up to `k = 3200`.)

## A further restriction on a sole missing start

The handoff's first task (its Section 7) asks for more necessary conditions on a sole missing
start `n`. Here is one. Suppose `n` is the least counterexample. Then every member of its tree
`P(n)` also fails to reach 1, so no member may lie below `n`. Two hypotheses supply this:
* minimality: every integer below `n` reaches 1;
* permanence: `n` never reaches 1, so neither does anything whose orbit passes through `n`.

A member of the tree is `(2^J n - e)/3^s`. For large `n` it lies below `n` exactly when
`2^J < 3^s`, and whether it exists depends only on `n` modulo `3^{s+1}`.

* Modulo 9 this excludes `n = 2 mod 3`, through the predecessor `(2n - 1)/3`. It also excludes
  `n = 4 mod 9`, through `(8n - 5)/9`, a predecessor of the predecessor `(4n - 1)/3`.
* The surviving share is 0.5556 of the classes modulo 27 and 81, then 0.5432, 0.5405, 0.5368
  and 0.5354 up to modulo `3^11` (`src/check_plateau.py`). It seems to level off near 0.53.
  It does not tend to 0, unlike the forward sieve:
  * a multiple of 3 has no predecessors;
  * about 30% of the other classes have trees that stay above `n` to the depth computed.
* The backward sieve depends on `n` modulo `3^k` and the forward sieve on `n` modulo `2^k`. So,
  by the Chinese remainder theorem, the two shares multiply.

This is elementary and probably known. It does not change the conclusion below: every sieve of
this kind leaves classes at every modulus.

## Where the two kinds of bound meet

Suppose a least counterexample `n` exists, and every integer below `n` reaches 1. Two
statements then bound the set `E` of starts that never reach 1.

* From below, Mazur's Theorem 1.1 (`notes/literature-2026.md`). `E` contains the tree of `n`,
  and when `3` divides `n` also the tree of `Syr(n)`, which is not divisible by 3. That
  theorem applies to numbers not divisible by 3, so `E` has lower density at least some
  `c_n > 0`. In the handoff's language, every long
  enough block has a share of at least about `c_n` of permanently missing starts.
* From above, Theorem 22 with `X = 0` and `2^B = n/2`: no member of `E` ever goes below `n`, so
  the share of `E` in `[1, 2^h)` is at most `C_A (log2 n - 1)^{-A}`. Corollary 65 gives a bound
  of the same kind for the tree of `n` alone.

The two are compatible as soon as `c_n <= C_A (log2 n - 1)^{-A}`. Nothing known prevents
that. On average over the odd `a`, the density of the tree of `a` is about `6.95/a` (the mean
`phi_odd` in the section "Where two independent orbits meet" of `notes/window-mixing.md`, from
the octave law), far below any power of `1/log a`. A contradiction
along this line would need a lower bound for the density of the tree of the least
counterexample of order `(log n)^{-A}`. That is a statement about one tree, and it fails for
typical trees.

## What would be new

The new element is §5's use of the positions of the missing starts. While the missing starts
are many and known, it is a sharper finite test. For a single missing start it is the
least-counterexample problem, where the only information is that start's own orbit. Neither
Tao's estimate nor any density statement in this repository says anything about one orbit.
So §5 does not open a route that the density results here could feed.

The lemma of §6 is a clean, elementary statement about the "no unbounded orbit" half of
the conjecture. It is the part worth keeping, with the exponent improved above to any number
above `0.94996`.
