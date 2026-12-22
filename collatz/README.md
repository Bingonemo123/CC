# Collatz lab

Working material for the handoff *Collatz research handoff — Counting by odd steps with
unrestricted trajectory height*. The task taken up here is its "first priority": the band
average `E_i` of Section 4.

**Read `notes/findings.md` first, then `notes/first-passage.md`.** In short:

* The handoff's finite identities check out.
* The missing estimate `E_i <= M / (sqrt(i) (ln i)^2)` is not proved, and the measurements say
  it is not a missing logarithm. On exact data up to 65536-bit starts the band average is a
  constant times the probability that the odd-step count equals the budget. It is small only
  where almost every start of the level has already been found, which is what the argument is
  supposed to deliver.
* In the mirror map `3n - 1`, where three basins coexist, the same average with true fates
  stays at `0.23 / sqrt(i)`. Nothing in the present method distinguishes the two maps.
* New exact statements: a random-walk floor showing that the `1/sqrt(ln N)` order of the pair
  estimate cannot be improved by synchronous meeting; transport identities for neighbour
  differences; a mean-value relation for the shell density of any tree.
* A proved replacement for the missing step, in descent form (`notes/first-passage.md`): the
  first-passage value of a uniform start has density at most about `(odd steps)^2 / 2` with
  respect to the uniform law at the landing level. Iterating the classical parity-vector
  argument through this bound gives: all but a vanishing proportion of `n` have an iterate
  below `(log n)^45`. The proof is elementary and machine-checked in its finite parts, but
  **its novelty has not been checked against the literature** (no access from here).
* For the tree of 1 the obstacle is at bounded heights, not in Section 4: every bound of this
  kind is void at the verified range `2^71`.

Nothing here proves or disproves the Collatz conjecture.

## Layout

| Path | Purpose |
|---|---|
| `notes/findings.md` | results, with each statement marked exact, measured or heuristic |
| `notes/first-passage.md` | pointwise landing bound and descent to polylogarithmic height, with proofs |
| `notes/pair-chain.md` | independent derivation of the pair estimate and its floor |
| `results/*.tsv` | tables produced by `src/summarize.py` |
| `src/check_handoff.py` | brute-force checks of the handoff's finite claims and of the new identities |
| `src/core.h`, `src/pair.c` | 64-bit starts: neighbour statistics for `3n+1` and `3n-1` |
| `src/big.h`, `src/win.c` | exact window engine, any height, lineage merging |
| `src/check_win.py` | the engine against a direct Python computation |
| `src/chain.c` | Monte Carlo of the pair chain `(J, g)` |
| `src/landing.c` | spread of fixed odd-count classes over short intervals |
| `src/passage.c` | first-passage statistics for every start of a block |
| `src/descent_bound.py` | numerical value of the bound of Theorem 5 in `notes/first-passage.md` |
| `src/neg_descent.py` | mirror-map windows relabelled by descent |
| `src/analyze_win.py`, `src/analyze_neg.py`, `src/flux_law.py` | band averages from window files |
| `src/run_grid.sh`, `src/summarize.py` | the full grid and its tables |

## Running

    make
    python3 src/check_handoff.py
    python3 src/check_win.py
    bin/pair 1 10 58 8 2000000 1          # P(r(n) != r(n+1)) by height
    bin/chain 65536 400000 1              # sqrt(t) * P(not met by t)
    bin/win 1 4096 64 100000 1 w.txt      # 100000 windows of 4096-bit starts, L = 64
    python3 src/analyze_win.py w.txt 0.4 0.6
    bin/win -1 4096 64 100000 1 m.txt     # the mirror map
    python3 src/analyze_neg.py m.txt 0.4 0.6

    bin/landing 64 16 600 0               # spread of the class with 32 odd steps in 64 ticks
    bin/passage 26 18                     # first passage of all 26-bit starts below 2^18
    python3 src/descent_bound.py 1000000  # Theorem 5 evaluated for million-bit starts

A window file has one line per window: the odd-step counts of `D`, `2D`, `3D` as `count:members`
lists separated by `|`. For the mirror map the key is `1000000 * cycle + count`.
