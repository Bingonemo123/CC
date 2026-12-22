# What the literature says in December 2026

**How this was obtained.** From web-search summaries on 22 December 2026. The papers
themselves could not be opened from this environment (arxiv.org, ssrn.com, zenodo, the
authors' sites are outside the network allowlist), so every line below is a search engine's
summary of an abstract or of a third party's description. Dates and author lists conflict
between sources for several items. Nothing here was verified, and none of the 2026 items is
known to me to be refereed. Several are described as developed with AI assistance and some
come with Lean developments whose scope I could not inspect. Treat every 2026 line as a
claim.

## Established background

- **Terras 1976, Everett 1977.** Almost every `n` (natural density) has an iterate below `n`.
- **Allouche 1979; Korec 1994.** Almost every `n` (natural density) has an iterate below
  `n^theta`, for `theta > 0.869`, then for every `theta > log 3/log 4 = 0.7924`.
- **Tao 2019** (*Almost all orbits of the Collatz map attain almost bounded values*,
  [arXiv:1909.03562](https://arxiv.org/abs/1909.03562), Forum of Mathematics Pi 2022). For
  every `f` tending to infinity, `Col_min(N) < f(N)` for almost all `N` in *logarithmic*
  density. The introduction, as summarized: it is tempting to iterate the earlier results to
  lower `theta`, but the uniform measure has no invariance under the map, so the iteration
  "may send almost all of `[1, x]` into a very sparse subset of `[1, x^theta]`"; and it is
  "plausible that some refinement" would give natural density.
- **Krasikov and Lagarias 2003.** At least `x^0.84` integers below `x` reach 1.

## Claims of 2026

**Natural density, polylogarithmic height, elementary method.**

- I. A. Shaik, *Polylogarithmic descent for almost all Collatz orbits in natural density*
  ([SSRN 7290240](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7290240),
  [Hexagon 2610.00299](https://hexagonmath.org/2610.00299v1),
  [author's copy](https://shaikidris.github.io/paper/collatz-first-passage.pdf)). Abstract as
  summarized: for any `f` tending to infinity, almost every `n` has an iterate below
  `(log n)^A f(n)` with `A = A_FP = 9.9911...`; for each `A > A_FP`, all but
  `C X/(log X)^q` integers below `X` have an iterate below `(log n)^A`, with
  `q = A/(2 A_FP) - 1/2`; descent below a fixed multiple of `(log n)^{A_FP}` is not
  established. Method: parity-vector counting and first-passage analysis. Lean packages are
  listed ([FirstPassageLinearTransport](https://github.com/shaikidris/FirstPassageLinearTransport)).
  An earlier item of the same line reaches the stretched-logarithmic scale
  `exp((log n)^{1-delta})`
  ([aixiv 260807.000002](https://aixiv.science/abs/aixiv.260807.000002); its author line is
  unclear).

  *Relation to this repository.* `A_FP = 1/(2 c(1))` with `c(1) = 1 - H2(1/log2 3)`, and
  `q = A c(1) - 1/2`: exactly the exponent and rate of Corollary 9 in
  `notes/first-passage.md`. So that note is an independent derivation of the same result,
  slightly weaker at the critical exponent. Its Theorem 5 (loss `(log n)^2`, exponent 40)
  was found first and without knowledge of the preprint; Theorem 8 was written after seeing
  the exponent `9.9911` in a search result, from a refinement I had already sketched, and
  without seeing the preprint's argument.

**Natural density, any threshold tending to infinity (Tao's conclusion in natural density).**

- Allikvere, *Almost all Collatz orbits attain almost bounded values in natural density*
  (Zenodo, DOI 10.5281/zenodo.21499244, v2 dated 22 July 2026). A third party summarizes the
  rate as `O((log N_0)^{-1/29} + x^{-1/2000})` for the proportion of starts up to `x` that do
  not get below `N_0`.
- L. Mazur, a natural-density analogue of Tao's theorem with rate `O((log N_0)^{-d})` for
  every `d < 5/143` (as summarized).
- Y. D. Luo, A. Kolpakov, H. al-Jammas, *Ternary residue mixing and natural density descent
  for the Collatz map* ([SSRN 7434138](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7434138)).
  Abstract as summarized: primitive ternary Fourier coefficients decay faster than any power
  of the conductor; an l1 mixing theorem; exact affine identities for valuation words and the
  Chinese remainder theorem transfer the mixing "from the residue model to uniformly chosen
  integers in long intervals". A companion Lean development "checks selected finite
  identities and the deductions from stated local estimates".

**Positive density of the tree of 1.**

- L. Mazur, *Positive lower density of Collatz predecessors*
  ([ProofAtlas, v1.0 of 6 September 2026](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)).
  As summarized: for every fixed positive `a` not divisible by 3, the starts whose orbit
  reaches `a` have positive lower natural density; corollary: if some positive orbit does not
  reach 1, the starts that do not reach 1 have positive lower density. The constant is
  existential. Lean declarations are recorded on the site; one audit note calls the review
  status "author-verified".
- L. Mazur, *Explicit positive-density Collatz convergence in logarithmic time*; announcement
  ([X](https://x.com/LechMazur/status/2096464472973975782)): for every large `X`, at least
  `cX` integers below `X` reach 1 within `10.46 ln n` steps. A separate item (*Explicit
  positive lower density for the Collatz conjecture*,
  [Hexagon 2610.00249](https://hexagonmath.org/2610.00249v1)) is summarized as giving a
  count `floor(N / 2^(2^(2^163)))`.

**Coalescence of two trajectories.**

- A. Petojević and S. Tamura, *Coalescence of orbits, natural density of invariant sets and
  primes for Collatz-type maps* ([arXiv:2611.39424](https://arxiv.org/abs/2611.39424),
  29 November 2026). Abstract as summarized: the probability that two trajectories have not
  merged after `n` steps has a lower bound of order `n^{-1/2}` and an upper bound with an
  effectively computable constant, the sharp order for each fixed nonzero shift.

  *Relation to this repository.* This is the pair estimate of the handoff. The lower bound of
  order `n^{-1/2}` is Theorem 1 of `notes/findings.md` and `notes/pair-chain.md` (proved
  there); the upper bound is Proposition 5 of `notes/pair-chain.md`, which is only an outline.

**Seen in passing** (titles only): *A structural reduction of the Collatz conjecture to
one-bit orbit mixing* (arXiv:2603.25753); *Collatz orbits from a dyadic block: a per-scale
error exp(-c (log log x)^2) in Tao's telescoping, and passage times* (rstation.ai);
*Exploring Collatz dynamics with human-LLM collaboration* (arXiv:2603.11066); a predecessor
bound with exponent 0.90 (ProofAtlas).

## What this means for the handoff

| handoff item | status in this repository | claimed elsewhere in 2026 |
|---|---|---|
| pair estimate `Pr(r(n+h) != r(n)) <= C sqrt((1 + ln h)/ln N)` | floor proved; upper bound outlined | sharp order with effective constant (Petojević, Tamura) |
| missing estimate of Section 4 | circular for the tree of 1; in descent form it follows from Corollary 9 | the descent form is Shaik's theorem |
| descent to bounded height in natural density | not reachable by counting; needs 3-adic mixing (`notes/first-passage.md`, last sections) | Allikvere; Mazur; Luo, Kolpakov, al-Jammas |
| positive density of the tree of 1 | not reachable here: every bound is void at `2^71` | Mazur; explicit versions |
| density one for the tree of 1 | open | by Mazur's corollary it would be equivalent to the conjecture |

Three consequences.

1. **Density one is the conjecture.** If the predecessors of every `a` not divisible by 3
   have positive lower density, one orbit that avoids 1 makes the complement of the tree of 1
   positively dense. So "the tree of 1 has density one" implies the conjecture. A programme
   whose final statement is density one cannot be easier than the conjecture, whatever
   bookkeeping it uses.
2. **The useful intermediate targets are explicit.** An explicit positive density, an
   explicit rate in the natural-density descent, and the height at which the bounds start to
   have content. On the last point this repository has exact numbers
   (`src/descent_bound2.py`): the elementary method has content down to about `2^513` for
   1000-bit starts and `2^572` for 10000-bit starts, and never near `2^71`.
3. **The first thing to do is to read three papers**: Shaik's (to compare its transport lemma
   with Lemma 7 and Corollary 2 here), Mazur's positive-density paper (the constants, and
   what exactly the Lean development covers), and Petojević and Tamura (the upper bound for
   coalescence, which is the handoff's pair estimate). They are not reachable from this
   environment; placing the PDFs in the repository, or allowing `arxiv.org` in the
   environment's network settings, would let a later session check them against the notes.

## Sources

- [Tao, arXiv:1909.03562](https://arxiv.org/abs/1909.03562)
- [Shaik, SSRN 7290240](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7290240)
- [Shaik, Hexagon 2610.00299](https://hexagonmath.org/2610.00299v1)
- [Shaik, author's copy](https://shaikidris.github.io/paper/collatz-first-passage.pdf)
- [FirstPassageLinearTransport (Lean)](https://github.com/shaikidris/FirstPassageLinearTransport)
- [Stretched-logarithmic descent, aixiv 260807.000002](https://aixiv.science/abs/aixiv.260807.000002)
- [Luo, Kolpakov, al-Jammas, SSRN 7434138](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7434138)
- [Mazur, Positive lower density of Collatz predecessors](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)
- [ProofAtlas formalization page](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)
- [Mazur, announcement](https://x.com/LechMazur/status/2096464472973975782)
- [Explicit positive lower density, Hexagon 2610.00249](https://hexagonmath.org/2610.00249v1)
- [Petojević and Tamura, arXiv:2611.39424](https://arxiv.org/abs/2611.39424)
- [ouroboros-natural-density (Lean; cites the natural-density preprints)](https://github.com/mathdiscoveries/ouroboros-natural-density)
