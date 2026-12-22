# What the literature says in December 2026

**How this was obtained.** Two kinds of source, marked below.

*Read.* Four papers could be read in full text (a fifth for one quotation, and the opening sections of a sixth, Tavares, below) through the public arXiv data mirror
(`storage.googleapis.com/arxiv-dataset`): Tao's paper (version 5), Petojević and Tamura
(arXiv:2611.39424v1), and the two arXiv papers of Chang (2603.25753v1 in full, 2603.11066v3
in part). What is said about them under "Read in full text" comes from the papers. They are
preprints (Tao's is published); reading a proof is not refereeing it, and what was and was
not checked is said there.

*Summaries only.* Everything else is from web-search summaries of 22 December 2026. Those
papers could not be opened from this environment (arxiv.org itself, ssrn.com, zenodo and
the authors' sites are outside the network allowlist), so each such line is a search
engine's summary of an abstract or of a third party's description. Dates and author lists
conflict between sources for several items. None of it was verified, and none of the 2026
items is known to me to be refereed. Several are described as developed with AI assistance
and some come with Lean developments whose scope I could not inspect. Treat every such
line as a claim.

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

## Read in full text

**A. Petojević, S. Tamura, *Coalescence of orbits, natural density of invariant sets and
primes for Collatz-type maps*, arXiv:2611.39424v1 (29 November 2026).** Read in full by a
separate reader for this repository; the chain of implications for the main upper bound
was checked by hand at the level of logic, the certified numerical constants and some
lemmas were not rechecked.

- *Setting.* `T` is the shortcut map. For a shift `c`, *balanced coalescence* of `n` and
  `n + c` by time `t` means `T^s(n) = T^s(n + c)` for some `s <= t` with the same number of
  odd steps on both sides. `f_t(c)` is the proportion of residues modulo `2^t` for which
  this has not happened. This is the handoff's pair event with one tick equal to one
  application of `T`.
- *Upper bound (their Theorem 13.19, which includes the `3n + 1` case).*
  `f_n(c) <= min{1, C sqrt( (1 + log(2 + |c|)) / (n + 1) )}` with an effectively computable
  `C` for which no value is given. A direct but weaker bound, linear in `log |c|` and
  of the order `1/sqrt(n)`, is their Proposition 12.13; the bound without a rate,
  `f_n(c) <= eps` for `n >= L(eps) log(2 + |c|) + n_0(eps)`, is their Proposition 12.1. This is the pair estimate of the handoff, and the paper does prove it.
  The paper attributes the `3n + 1` case to a preprint of D. Leen (Zenodo, October 2026),
  which could not be read.
- *Method.* A Markov chain on pairs: `T^n(beta + c) = 3^{k_n} T^n(beta) + B_n`; the level `k`
  is a martingale whose changes are fair signs; a fractional moment of the displacement
  contracts; a return to level 0 from level `k` within `n` steps fails with probability
  about `|k|/sqrt(n)`, and `|k|` is about `sqrt(log |c|)` when the displacement has
  contracted. No Fourier analysis. The chain is the pair chain `(J, g)` of
  `notes/pair-chain.md`.
- *Lower bound.* `f_n(c) >= sqrt(2/(pi (n + 1)))` for every `c != 0` (their Proposition
  12.3), without `log |c|`; the paper says that no matching lower bound in `c` is
  established. The reader's simulation gives `sqrt(t) f_t(1)` about 10 at `t = 12000`, so the
  constant `C` cannot be below about 9.
- *Density.* A comparison of logarithmic and natural density for `T`-invariant sets through
  coalescence (Proposition 12.26), and from it Tao's theorem in natural density
  (Corollary 12.27; priority is disclaimed in favour of preprints of Mazur and Nashida);
  a natural density exists for a `T`-invariant set if and only if a logarithmic density
  does (Proposition 12.30), existence itself being quoted from a second preprint of Leen;
  versions in arithmetic progressions to moduli up to `x^kappa` and among the primes.
- *Equidistribution of invariant sets.* Two integers whose orbits coalesce are in an
  invariant set together, so such a set is nearly invariant under small shifts. From this:
  for every odd modulus `d` the classes modulo `d` carry equal shares of a `T`-invariant
  set up to `O_d((log x)^{-1/2})` (Lemma 12.39, Proposition 12.16), and uniformly for all
  moduli `Q <= x^kappa` up to `4 eps` (Theorem 12.40).
- *A criterion for the density.* With `F(x)` the number of members up to `x` and `F_2(x)`
  the number of those congruent to 2 modulo 3, the identity
  `F(x) - F(x/2) - F(3x/2)/3 = (F_2 - F/3)(3x/2) + O(1)` gives: a natural density exists if
  and only if `int (F_2(x) - F(x)/3) x^{-2} dx` converges (Proposition 12.35), in particular
  if `|3 F_2(x) - F(x)| <= x h(log x)` with `h` integrable (Corollary 12.37). Remark 12.38
  notes that the bound `(log x)^{-1/2}` from coalescence is not integrable.
- *Open problems stated there.* Problem 14.6: whether arithmetic cancellation improves the
  bound `(log x)^{-1/2}` for a fixed odd modulus, and whether the defect integral above is
  absolutely convergent for every finite-defect invariant set, with a usable bound for its
  tail. Another problem asks for the densities of the three basins of `3x - 1`, or a
  certified procedure for them, and remarks that numerical frequencies without a proven
  remainder do not certify anything.
  Nothing about windows `[X, X + H)` with `H` small against `X`, nothing about the number of
  steps, and nothing about the Syracuse law modulo powers of 3 beyond `n^{-1/2}`; an
  exponential rate is posed as an open problem.

  *Relation to this repository.* (1) The handoff's pair estimate is their Theorem 13.19.
  Proposition 5 of `notes/pair-chain.md` was only an outline; that note now has a full
  proof by their mechanism, in its own coordinates: without a rate (Theorem 2, which is
  their Proposition 12.1 in a weaker form; reviewed independently) and with the rate
  (Theorem 3, their Theorem 13.19; not reviewed). Theorem 1 there (the floor `n^{-1/2}`) is their Proposition 12.3.
  (2) Theorem 32 of `notes/window-mixing.md` (invariant sets have a natural density) is the
  statement they quote from Leen (his Theorem 2, also for sets invariant above a
  threshold); the proof there is by another route. (3) Theorem 22 of that note for a full
  block is their Corollary 12.27, with a rate; for short windows it is not in this paper.
  (4) Theorem 38 of that note bears on their Problem 14.6 for the map `3n + 1` and the
  moduli `3^k`: given the mixing estimate of Tao's paper, the bound `(log x)^{-1/2}` becomes
  `C_A (log x)^{-A}` for every `A`, with constants that do not depend on the set, so the
  defect integral is absolutely convergent and its tail beyond `X` is at most
  `C_A (log X)^{1-A}`. The constants are not computed, so this is not the "usable bound"
  the problem asks for. With their Corollary 12.37 it gives the existence of the density a
  second time. Equidistribution modulo other moduli, without a rate better than
  `(log x)^{-1/2}`, is theirs (Theorem 12.40) and is not improved. (5) The slow oscillations
  of such densities described in that note (roots of `e^{s log2 3} = 2 e^s - 1`) are a
  quantitative form of their remark that numerical frequencies certify nothing; their
  Problem 14.6 asks for sharp rates in the comparison of `F(x)/x` at nearby scales, and the
  roots show which rates cannot be expected. (6) Lemma 40 and Theorem 41 of that note give
  explicit rates of this kind for the map `3n + 1`: `F(x)/x` changes by at most
  `C (log x)^{-1/28.6}` when `x` is multiplied by a bounded factor, and it is within
  `C (log x)^{-1/28.6}` of the density, with constants independent of the set. The first
  is the "effective modulus" that their Problem 14.6 says is available from a finite net
  of translations generated by `log 2` and `log 3`, with the exponent worked out from
  Rhin's estimate for `|u log 2 + v log 3|`. The second needs the summable error of (4)
  and is not in their paper as far as I read it.

**E. Chang, arXiv:2603.25753v1 (one-bit orbit mixing) and arXiv:2603.11066v3 (human-LLM
collaboration).** The first was read in full, the second in part. Neither proves anything
that bears on this repository. The first has elementary block-frequency identities and a
balance theorem whose stated sign disagrees with its own table; its reduction of the
conjecture rests on a condition imported from the second paper and treated for a few
depths only. The second calls itself "not a complete proof"; its main theorems are
conditional on hypotheses of which one is conceded to fail for convergent orbits. What it
proves about ensembles is classical in substance: the valuations are independent and
geometric in natural density, and the odd `n` that are not below their start after `k`
cycles have density at most `e^{-0.1465 k}`. There is no central limit theorem for step
counts in either (one is stated as an empirical observation), nothing modulo powers of 3
and nothing on short intervals.

**J. L. Simons, *Cycles and divergent trajectories for a class of permutation sequences*,
arXiv:2205.10582v1 (2022).** Read only for one quotation. Its Section 3 applies "Rhin's
proposition on p. 160" (G. Rhin, *Approximants de Padé et mesures effectives
d'irrationalité*, Progress in Math. 71 (1987), 155–164) in the form
`|u_1 log 2 + u_2 log 3| >= H^{-13.3}`, `H = max(|u_1|, |u_2|)`. This is the measure of
irrationality of `log2 3` used in Theorem 41 of `notes/window-mixing.md`. Rhin's paper
itself was not read. A search summary says that the exponent 7.616 holds for all large
`H`; that was not verified and is used only in a conditional remark
(`notes/window-mixing.md`, after D(13.3)). Zudilin's survey (*An essay on irrationality
measures of pi and other logarithms*, arXiv:math/0404523v2, Section 3, read for this)
quotes from Rhin's paper only Theorem 3: `mu(gamma) < 8.616` for every nonzero `gamma` in
`Q log 2 + Q log 3`. That bounds `|q gamma - p|` for one fixed `gamma`; the forms
`b log 2 + c log 3` with independent `b, c` that D(nu) needs are not covered by it, and the
survey does not mention 7.616.

**T. L. Draper and F. A. Saad, *Space–entropy lower bounds for random sampling*,
arXiv:2607.14503v1 (July 2026).** Read only for one citation (through arXiv's public
mirror on Google Cloud Storage). It defines the linear independence measure with `H` the
largest coefficient of the logarithms and quotes `nu(1, ln 2, ln 3) <= 4.116201` as Theorem 1
of I. V. Bondareva, M. Yu. Luchin and V. Kh. Salikhov, *Symmetrized polynomials in a problem
of estimating of the irrationality measure of number ln 3*, Chebyshevskii Sbornik 19.1
(2018), 15–25 (in Russian; not reachable from here). The title and the abstract seen in a
search concern `ln 3` alone. Whether that theorem covers forms `b ln 2 + c ln 3` with
independent `b, c`, which is what would improve D(13.3), is not confirmed, and it is not used.

**Two preprints of November 2026 on divergent orbits, read for relevance only** (abstract,
introduction, and a search of the text for density statements; through the same mirror).
J.-L. Verger-Gaugry, *Divergent trajectories in the 3x+1 problem and a S-units equation*,
arXiv:2611.14569v1, assumes a divergent trajectory and studies the primes dividing its local
minima through a finiteness theorem of Bennett and Billerey on S-unit equations; its
"density of a trajectory" is a density of primes, not of starts, and it says nothing about
`d(D)`. O. Vasilyev, *Up or down at every integer: Collatz-type maps of arbitrary sets and
the up-down graph*, arXiv:2611.20344v2, studies the maps `x -> ceil(3x/2)` on a set `S` and
`ceil(x/2)` off it; it shows that the density of `S` says little about boundedness, and that
removing the odd numbers `≡ 9, 15 (mod 16)` from the up-set gives a map whose orbits provably
reach `(1, 2)`. Neither bears on the question left open here (whether unbounded orbits have
density zero).

## Claims of 2026 (summaries only, except where marked)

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

**Densities of predecessor sets.**

- A preprint on Preprints.org (202610.2552, versions 3 and 4 of 2026; author not seen) on
  the maps `T_{3,c}`, `c >= -1` odd. As summarized: every completely invariant set, and so
  every predecessor set, has a logarithmic density (from first-passage estimates of
  Gonçalves, Greenfeld and Madrid), a natural one given Allikvere's transport, and a positive
  one by Mazur's results; a residue-class lower bound for the means of `a h(a)` in terms of
  the Syracuse law is proved (compare Corollary 52 of `notes/window-mixing.md`); a matching
  upper bound and an exact profile are conjectured, and an appendix of the later version
  reduces the upper bound, conditionally, to the uniform integrability of a "predecessor
  potential" of the odd targets. Not read (the host is not reachable from here). Its open
  upper bound concerns averages over targets; Corollary 65 of `notes/window-mixing.md` bounds
  single targets through their least ancestor, and the measurement there shows that `a h(a)`
  is not bounded pointwise (it reaches 5199 in `[2^20, 2^21)`).

**Positive density of the tree of 1.**

- L. Mazur, *Positive lower density of Collatz predecessors*
  ([ProofAtlas, v1.0 of 6 September 2026](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)).
  **Read here** (December 2026, the whole paper, 8 pages). Theorem 1.1: for every positive
  `a` with `3 ∤ a` there are `c_a > 0` and `X_a` with `#{x < X : x reaches a} >= c_a X` for
  every `X >= X_a` (ordinary map `n/2`, `3n + 1`; `a` need not reach 1 and may be even).
  Corollary 1.2: either every positive integer reaches 1, or the starts that do not have
  positive lower density; so upper density one for the tree of 1 implies the conjecture.
  This is exactly the input of the handoff's Step 6.
  *What the proof consists of.* (i) Section 2, elementary: for every residue modulo `3^q`
  there is an arbitrarily large odd `R` that reaches `a` and never returns to itself under
  the Syracuse map (the numbers `R_k = ((3 r_0 + 1) 4^k - 1)/3` with
  `v_3(R_{k+h} - R_k) = v_3(h)`, and the fact that only finitely many periodic points reach
  `a`). (ii) Proposition 3.1, the analytic input, taken from the author's preceding paper
  (*Explicit positive-density Collatz convergence in logarithmic time*, v2.0, ProofAtlas,
  5 September 2026): for a seed `R` in a suitable residue class and `3^k <= X`, a family of inverse
  paths ending at `R`, with sources `x_w` in `[X, 32X)` and selected weights
  `v_w <= 3^d 2^{-A}`, such that `sum_w v_w sum_{j <= J} 4^{-j} rho_k(Psi_j(x_w))`, with `rho_k`
  the mod-`3^k` law of the Syracuse random variable as a density and
  `Psi_j(x) = 4^j x + (4^j - 1)/3`, is at least `2/3` (here simplified), together with the
  mixing bound `<|rho_k - rho_m ∘ pi|>_k <= C_*/m^2`. (iii)
  Section 4, elementary: since `R` has no return, distinct paths have distinct sources;
  a count in residue classes removes the weight `rho_k`; this gives at least
  `3 Y/(256 R 3^m)` sources below `Y`. (iv) Section 5: reaching 1 is invariant in both
  directions along an orbit.
  *What was checked here.* Sections 2, 4 and 5 line by line: the valuation identity, the
  injectivity, Lemma 4.2 (`(32X/3^k + 1) <= 33X/3^k` because `3^k <= X`), the inequality
  `2/3 <= (8/9) 3^m U + 44 R C_*/m^2` and the choice `m = 132 R C_* + 1`, and the constant
  `c_a = 3/(256 R 3^m)`. I found no error. Proposition 3.1 is not proved in this paper
  (its Appendix A says which estimates of the preceding paper give it); that paper is
  listed next, and every step of its Sections 2 to 7 has been checked here (December 2026,
  the list there). *Appendix A, checked (December 2026).* A.1 is (2.2), (2.3) of that paper;
  the law of `Y_k` there is the law of Tao's `Syrac(Z/3^k Z)` (the same sum with the
  geometric variables relabelled), so (2.3) is Tao's Proposition 1.14. A.2 uses (8.7)
  (`prod p_j >= 255/256`, checked) to choose a unit class `y` modulo `3^q` with
  `g_N(y) >= 255/256`, and then bounds the later central variation, the last-block
  comparison and the excluded last-block mass by `1/16`, `1/8`, `1/8` from the explicit
  majorants of Section 8.3, which were not checked. That step does not need them: the
  three errors are bounded uniformly in the representative `R >= 16^b` and in `X` by
  tails that tend to 0 (items (e) and (f) there: the terminal comparison error is at most
  `(sigma_n + 1) C_b (n+1)^3 G^n (2/3)(2 C_6 (8/b_n)^6 + 4 e^{-b_n/2560000} + 2^{-(K_n+1)})`,
  the removed mass at most `(sigma_n + 1) C_b (n+1)^3 G^n (2/3)(4 b_n + 4) e^{-b_n/16384}`, and
  the central variation tail `sum_{j >= N} E_j`; all depend only on `b`, `C_6`, `n`). The
  larger caps `K_j = 16 + floor(j/100)` keep these bounds of the same form (`K* <= 17n(n+1)`,
  `sigma_n` stays quadratic, the overshoot term becomes smaller, (6.2) holds for all `j`);
  they are also what makes (8.7) true, and so the `2/3`: with the caps of Section 3,
  `prod p_j < 2^{-99}`. Two thresholds, both fixed before `y`, are then chosen: one for the
  central variation and one beyond which the terminal errors are small at the stage used.
  This makes the sum of the three errors below `255/256 - 2/3`, and (3.6) holds with `2/3`
  as stated (any positive constant would do for the theorem). A.3 is the
  reduction of Proposition 5.3 (item (g)), and A.4 is Lemma 6.2 (item (h)) with
  `X > 16^{b_n}/(4 * 3^{b_n}) >= 3^{k_n}`. So the predecessor theorem, without its
  explicit constants, rests on Tao's Proposition 1.14 (published) and on steps checked
  here and by an independent review (see the next entry). As stated, the constants are not effective (the seed `R` is existential); Lemma A
  of `notes/predecessor-constant.md` bounds the seed explicitly (`R <= K_0 a`), and Proposition B
  there gives `log(1/c_a) = O_A(a^{1/A})` for every `A`. The paper states that the main theorem and
  the corollary have a Lean 4 formalization with only the standard axioms, and that the
  exposition and Proposition 3.1 as a combined statement are not themselves formally
  checked; it was written with substantial help from AI models and has had no human peer
  review. I have not looked at the Lean code.
  *What it gives with this repository.* With Theorem 32 of `notes/window-mixing.md` (the
  tree of 1 has a natural density) and the preceding paper's positive lower density of
  the tree of 1, the density `d_1` exists and is positive, and the conjecture is
  equivalent to `d_1 = 1`. With Corollary 6 of `notes/pair-chain.md` it is equivalent to:
  for some fixed `W`, every `W` consecutive integers beyond some point contain a start
  that reaches 1. Neither of these is a step towards a proof: they say what would suffice,
  and every tool here treats all trees alike.
- R. A. Tavares, *Wirsching's Positive-Predecessor-Density Program: Proofs of Conjectures 1
  and 3*, arXiv:2608.27617v1 (27 August 2026, math.GM, unrefereed). Read here: abstract,
  introduction, related work and its Section 3; not the proofs. What it says about the
  state of the question at the end of August 2026: the published record for the number of
  predecessors of a fixed `a` below `x` is still `x^0.84` (Krasikov and Lagarias); an
  unrefereed preprint of Mazur with a Lean formalization gives `x^0.90` (*Certified `x^0.90`
  lower bounds for Collatz predecessor sets*); Wirsching (2003) reduces a predecessor
  density of order `x/a`, uniform in `a`, to a chain of five conditions, of which the
  preprint claims to prove all but one implication (Wirsching's Conjecture 2), which it
  does not attack. Mazur's positive-density paper above is dated a week later and is not
  mentioned. The order `x/a` agrees with what one expects from the walk: an orbit has about
  `1/delta = 2.4` odd members in each binary scale, so the densities of the predecessor
  sets of the odd `a` in `[X, 2X)` add up to about `2.4` and are of size `1/a` on average.
  Wirsching's first condition, as described there, is a lower bound for the number of
  predecessors with `l` odd steps and `k` even steps against its 3-adic average, for `k`
  within `delta sqrt(l)` of `l`; his Theorem 1 derives positive density from it.
  Theorem 47 of `notes/window-mixing.md` goes the other way, in the mean: the number of
  predecessors with exactly `j` odd steps at each scale is the normal density times a
  profile whose size is the density of the predecessor set.
- L. Mazur, *Explicit positive-density Collatz convergence in logarithmic time*, v2.1 of
  6 September 2026 ([ProofAtlas](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/);
  announcement [X](https://x.com/LechMazur/status/2096464472973975782)). **Read** (all
  sections; what was checked is listed below). Theorem 1.1:
  with an explicit rational `c > 0` and an explicit integer `X_0`, for every `X >= X_0` at
  least `cX` integers `n < X` reach 1 within `10.46 ln n` steps of `n -> n/2, 3n + 1`. So the
  tree of 1 has positive lower density, and by Theorem 32 of `notes/window-mixing.md` its
  natural density `d_1` exists and is positive. The tool is the fine-scale mixing of the
  Syracuse random variables modulo `3^q` (Tao's Proposition 1.14) with the exponent 6, and
  Section 8 gives it with an explicit constant: `<|rho_q - rho_m ∘ pi|>_q <= 2C/(3 m^6)`,
  from a bound `C_* h^{-6409}` for the primitive Fourier coefficients at the level `h`
  (Lemma 8.1). The paper says that this estimate is proved in the accompanying Lean
  development, not assumed. The constants are of tower size: `C_*` contains
  `2^{8192 * 6409 * 2^{3 * 2^170}}`, and the paper says that no practical range is claimed.
  *For this repository.* This is an explicit form of the input T3 that Theorem 32 of
  `notes/window-mixing.md` takes from Tao (there with every exponent `A`; with the
  exponent 6409 only, the argument would have to be redone). It does not revive the hope
  of using the verification below `2^71`: the error term of that proof is of order 1 at
  every height that can be verified, whatever the constants (section "Invariant sets"
  there), and the constant here is astronomically large in addition.
  *The proof (Sections 2 to 7).* A weighted family of inverse Syracuse histories ending at
  a seed `M` with `Syr(M) = 1`, built from words that cross a barrier at prescribed scales
  `b_{j+1} = b_j + floor(b_j/100)`; each history is paired with the mod-`3^k` density `rho_k`
  at its endpoint. (i) Proposition 3.1: the paired sums `Z_n(M)` change by a summable
  amount `E_n`, uniformly in `M`; this uses the mixing (2.3) and a bound for how many
  histories share a residue class (3.9). (ii) Proposition 4.2: the mean of `Z_N` over the
  units modulo `3^q` is `prod p_j >= p > 0`, so some unit class has `Z_N >= 2p/3`, and
  `(4^j - 1)/3` runs through every class (lifting the exponent); so one seed has a positive
  limit. (iii) Propositions 5.2 and 5.3: a last word brings the sources into `[X, 32X)` for
  every large `X`, and the weight `rho` is removed at the cost of the factor `3^m`, by
  mixing with the exponent 2 and the permutation `x -> 4^j x + (4^j - 1)/3` of the classes.
  (iv) Lemma 6.1: a source's orbit meets `M` only once, so each source carries one history,
  of weight at most `M/x`; hence the number of sources is at least `X U/M`. (v) Section 7:
  every counted source reaches 1 within `10.46 ln x` steps. *Checked here:* the plan, (ii),
  (iv), the reduction formula in (iii), Lemma 6.2 and Proposition 6.3 (the assembly), and
  the exact inequalities (7.2), (7.8) and (7.9) in 60-digit arithmetic ((7.9) holds with
  the margin `0.0002`). The PDF text loses superscripts: `b_0 >= 32^5` and `b_0 = 512^5`.
  *Sections 3 to 5 in detail (December 2026; the computations are in
  `src/check_mazur_section3.py`, 22 checks, all pass).* No error was found. The steps, as
  reconstructed here (the PDF text loses brackets and superscripts: `K_j = floor(j/100)` in
  (3.4), `b = 2^80` and `K_j = 16 + floor(j/100)` in Section 8):
  (a) *The concentration bound.* `A - 2` has the cumulant `psi(l) = -l - ln(2 - e^l)`, and
  `psi(l) <= 1.35 l^2` on `|l| <= 1/4` (`8 l^2` is needed); Chernoff with
  `l = min(v/(16t), 1/4)` gives `2 exp(-min(v^2/(32t), v/8))`. The exact tails are at most
  0.5 times this for the `t` tested and every real `v` (the worst case is a left limit
  `v -> k+1`, ratio 0.49299).
  (b) *(3.6).* An early central crossing (`A_{l_b} >= H(l_b)`, the lower-endpoint condition
  failing; crossings strictly before `l_b` are allowed and cost nothing) or a late miss means
  `|A_s - 2s| >= 0.415 m_b - 1 >= m_b/3` at one of at most `2b + 2` depths `s <= 2b`, each
  of probability at most `2 exp(-m_b^2/(576 b))` (as `m_b/24 >= m_b^2/(576 b)`). The barrier
  does not decrease, so the gap at the crossing step is at least 1, and memorylessness
  removes exactly `2^{-(K+1)}`. The strip constant uses `e^x >= x^35/35!`.
  (c) *(3.7).* On the event that the last `|w|` letters of the chain `Y_q` are `w`,
  `Y_Q = Phi_w(Y_{Q-|w|})` with `Y_{Q-|w|}` independent of them; so `T_w rho_{Q-|w|}` is
  `(2/3) 3^Q` times the law of `Y_Q` restricted to that event (checked exactly modulo `3^5`),
  and for a prefix-free `V` the sum is at most `rho_Q` with the missing mean
  `(2/3)(1 - p(V))`. Replacing `rho_k` by `rho_{Q-|w|}` costs `(2/3) C_A k^{-A} p(V)` by
  Lemma 2.1, and `rho_Q` against `rho_l` costs `(2/3) C_A l^{-A}`: (3.7) holds with the
  factor `2/3` on all three terms.
  (d) *(3.9).* In a class with fixed total depth `D` and valuation `A` the weight
  `W = 3^D 2^{-A}` is fixed and `W R + beta = M` with `0 <= beta <= 2^{b_0+1}` (one word has
  offset at most `(3/2)^d <= 2^b`, and the tail sums because the next weight is at most
  `16^{-floor(b/100)}`). `R` and `D` fix the history (the forward orbit and its first
  crossings), so a class adds at most `W (2^{b_0+1}/(W 3^q) + 1)` to `H_{n,q}(y)`, and
  `W <= 16^{b_0 - b_n}` because `sum_j floor(b_j/100) = b_n - b_0`. The range of `A`: with
  `sB(x) = B(x)` for `x >= 0` and `-B(-x)` for `x < 0`, `sum_j sB(d_j - b_j)` differs from
  `B(D) - B(B*)` by less than `n + 1`.
  (e) *(3.10), (3.11).* `W* <= 2n b_0^{3/5} G^n` since `(101/100)^{3/5} <= G`,
  `K* + 4n + 1 <= 6(n+1)^2`, both moduli are below `2 b_n`, and with `k_n >= b_n/8`,
  `b_n >= b_0 (201/200)^n` and `2^{-(K_n+1)} <= 2^{-n/100}` the increment is at most
  `C (n+1)^3 (q_1^n + q_2^n)`, `q_1 = 0.9768`, `q_2 = 0.99955`. Only `M >= 16^{b_0}` enters, so
  the bound is uniform in `M`, that is, in the representative `R`.
  (f) *Proposition 5.2.* Per word, `2^A 3^{-d}` lies in `[(4/3)^b/2, 2^{K+1} (4/3)^b]`, and
  `M - beta` in `[M/2, M]`; so all generation-`n` endpoints lie within the factor
  `2^{K* + 2n + 1} <= 2^{sigma_n}` of one another, and the selected shifts take at most
  `sigma_n + 1 <= 5(n+1)^2` values whatever `X` and `R` are (the paper's remark that "C may
  depend on M" understates this: the constant is seed-independent). For each shift, (3.7) applies to the full
  first-crossing family; the barrier is at least `2 e_b` from its mean at `l_b` and at
  `h_b` (`H(l_b) >= 2 l_b + 2 e_b` uses `u >= 0`), which gives the rejection
  `4 e^{-b/640000} + 2^{-(K+1)}` (the paper states the weaker `b/2560000`). In Lemma 5.1, a
  failure of (5.2) gives `A_{s-1} - 2(s-1) < -floor(b/8) + 3 <= -b/16`. The budget
  `z/4 + z/8 + z/8` leaves `a = z(M)/2`.
  (g) *Proposition 5.3.* Reducing the last valuation by `2j` keeps it positive (the
  partial sum before it is below the barrier) and keeps every predicate; the source becomes
  `4^j x + (4^j - 1)/3` and the weight is multiplied by `4^{-j}`. The coarse part is
  `(8/9) 3^m U` since `rho_m <= (2/3) 3^m`. For the error, each source of the reduced family
  has charge at most `P/x` (Lemma 6.1) and lies in `[X, 32X)` with `X >= 3^b >= 3^k`, so a
  class modulo `3^k` holds at most `33 X/3^k` of them, and `F_j` permutes `G_k`: the error
  is at most `44 P <|rho_k - rho_m o pi|>_k <= (88/3) P C_2/m^2`, within the stated
  `44 P C_2/m^2`.
  (h) *Lemma 6.2.* With `r_b >= 0.229 b - 1.42` and `b_{j+1} <= 1.01 b_j`, (6.2) holds when
  `0.0388 b_j - 2.83 > sigma_j + K_j + 1`, which the paper's `sigma_j + K_j <= b_j/200`
  gives for `b_j > 113`.
  (i) *Section 7.* For (7.3), a central word has `A_j L >= 2 d_j L - g |d_j - b_j| - L` and
  the terminal word `A >= 2s - floor(b_n/8)` by (5.2). (7.4) is the telescoped orbit, every
  odd value before 1 being at least `2^{2b-2}`. (7.5) and (7.6) follow, with
  `L/800 + 10^{-6} <= 219/250000`. (7.2) is the word-by-word bound
  `log R' >= log R + b g - 2L` with the shift loss `r_{b_n} L` at the last word.
  (j) *Section 8.3, first step.* `1 - p_j <= (2^{-23} + 2^{-16})(199/200)^j` and
  `prod p_j >= 255/256` (8.7).
  *Not checked:* Section 8.1, whose explicit mixing constant is proved only in the Lean
  development, and the explicit majorants of Section 8.3 after (8.7). *What it rests on.* For the qualitative statement (positive lower density
  with constants that are not computed) the only outside input is Tao's Proposition 1.14,
  which is published; with that, the qualitative statement rests on Sections 2 to 7, and
  every step of those has now been checked here (above).
  *Independent review (December 2026).* An independent review re-derived Sections 2 to 7 and
  (8.7) of this paper, and Sections 2, 4, 5 and Appendix A of the predecessor paper, with its
  own exact checks (the residue fibres and the law of `Y_q` modulo `3^q` for `q <= 5`, which
  matches Tao's printed table for `Syrac(Z/9Z)`; 445 actual first-crossing words against the
  size bounds of (3.5), Section 5 and Lemma 6.1; a two-generation toy of the composed residue
  function; the tails for real `v`). It found no fatal error and no unrepaired gap in either
  paper. Its one gap is the uniformity of Appendix A.2 of the predecessor paper, with the
  repair given there (and above); the rest are minor: the remark on Proposition 5.2 noted
  above, a value `>= p` in place of `>= 2p/3` in Proposition 4.2, slack in constants ((5.4)
  drops a factor `2/3`; `(2n+1) L` in (7.3) can be `n L`), and the wording of (3.6), which
  omits the lower-endpoint failure that the same estimate covers. The readings of the PDF
  text it needed are the ones listed above, and `32^5`, `512^5` for the starting scales. On
  this account it corrected items (a), (b), the summary of Proposition 3.1 and the Appendix
  A paragraph, and four points of the script (all applied). Its verdict: Theorem 1.1 of this
  paper without explicit constants, and the predecessor theorem with Corollary 1.2, are
  correct conditional only on Tao's Proposition 1.14.
  *The Lean development.* The source package (v2.1) has 389 Lean files and Mathlib (with the packages Mathlib uses) as its
  only dependency besides the standard Lean libraries. Its top-level file defines the
  ordinary map `n/2`, `3n + 1`, counts the `n < X` with `0 < n` and some `k <= C ln n` with
  `step^k(n) = 1`, and states `densityConstant * X <= count` for `X >= cutoff`, with
  `densityConstant > 0` proved: this is Theorem 1.1. The sources contain no `sorry`, no
  `admit`, no `axiom` declaration and no `native_decide`; compile-time code with effects
  occurs only in the verification files (one writes a JSON file). The authors' log states
  that the four public theorems use only `propext`, `Classical.choice` and `Quot.sound`. I
  have not compiled it; that is the check that would make the statement certain (it
  needs Mathlib built from source here, a few hours). A separate item (*Explicit
  positive lower density for the Collatz conjecture*,
  [Hexagon 2610.00249](https://hexagonmath.org/2610.00249v1)) is summarized as giving a
  count `floor(N / 2^(2^(2^163)))`.

**Coalescence of two trajectories.**

- A. Petojević and S. Tamura ([arXiv:2611.39424](https://arxiv.org/abs/2611.39424)): now
  read; see "Read in full text" above.
- Cited there and not readable from here: D. Leen, *Exact rates in Collatz
  synchronization* and *Brownian motion in Collatz orbits* (Zenodo, October 2026; the
  second is cited for "a natural density exists for every set invariant above a finite
  threshold"); O. J. Said Duran (density-one coalescence of consecutive integers, with a
  formal proof); H. Nashida (a power-saving bound for orbits above a fixed barrier).

**Seen in passing** (titles only): *Collatz orbits from a dyadic block: a per-scale
error exp(-c (log log x)^2) in Tao's telescoping, and passage times* (rstation.ai); a
predecessor bound with exponent 0.90 (ProofAtlas).

## What this means for the handoff

| handoff item | status in this repository | claimed elsewhere in 2026 |
|---|---|---|
| pair estimate `Pr(r(n+h) != r(n)) <= C sqrt((1 + ln h)/ln N)` | floor proved; upper bound proved by their mechanism in `notes/pair-chain.md` (Theorem 3, Corollary 5; the part without a rate reviewed independently) | proved, with an effective constant that is not computed: Petojević and Tamura, Theorem 13.19 (read) |
| missing estimate of Section 4 | not proved and not provable from the handoff's listed tools (they hold for `3n - 1`, where it fails); along an admissible budget sequence it holds only where all but a `(ln i)^{-2}` part of the level is already found, which is density one with a rate; in descent form it follows from Corollary 9 | the descent form is Shaik's theorem |
| descent to bounded height | in every window, with rate `(log Z)^{-A}`: Theorem 22 of `notes/window-mixing.md`, from the 3-adic mixing of Tao's paper | for a full block: Petojević and Tamura, Corollary 12.27 (read; from Tao's theorem by coalescence); Allikvere; Mazur; Luo, Kolpakov, al-Jammas (summaries) |
| law of the count `r` | normal, with total mass the density of the tree of 1: Corollaries 26, 27, 34 of `notes/window-mixing.md` | not found |
| the reciprocal sums over the levels of a tree; the count with exactly `j` odd steps on a block | limit `(1/2) ln(4/3)` times the density of the tree, and a local limit theorem in the mean over the scale: Theorems 46 and 47 of `notes/window-mixing.md` (reviewed independently) | not found in what was read, and the reviewer's searches found no published statement; the constant is the reciprocal of `2/ln(4/3) = 6.952` of the stochastic models for the total stopping time (Lagarias and Weiss 1992), which are statements about models; Pratiher (arXiv:1608.03600v8, read) conjectures an octave law with the same constant for the orbit points in `[y, 2y)` by residue modulo `3^k`; Wirsching's criterion (via Tavares, opening sections read) is the converse direction, pointwise |
| the handoff's three counts `C_R(D) + C_R(2D) - C_S(3D)` | equal to a count inside the one window `2D`, for every window, up to `O_A(L (log L)^{-A})`: Proposition 49 of `notes/window-mixing.md` (independently reviewed; the error term was repaired by the reviewer); with true fates and two real trees of `3n + 1` the mean shortfall at windows of length 64 is measured at `0.56/sqrt(K)`, with a constant that falls with the length | not found |
| the mean number of orbit points in an octave `[y, 2y)`, by residue class modulo `3^k` | the mean exists for every `y`, and its lower limit is at least the conjectured value `(2 ln 2/ln(4/3)) pi_k(r)`: Theorem 54 and Corollary 55 of `notes/window-mixing.md` (independently reviewed). For counts cut off at a fixed number, the upper half is equivalent to "the unbounded orbits have density zero", and the conjecture as stated implies that: Theorem 58 and Corollary 59 (independently reviewed). If neighbouring starts have orbits that meet (the pair estimate, first row), every invariant set of bounded orbits has its share `d(G)` of this mean for cut-off counts, and the excess sits on the unbounded orbits: Theorem 62 and Corollary 63 (newest; checked by me only so far; the averaging over shifts in the proof is that of Lemma 12.39 of Petojević and Tamura) | the octave law, Conjecture 7.1 of Pratiher (arXiv:1608.03600v8, read), stated with a heuristic derivation and numerical evidence; its question Q4 asks for a proof "in any averaged form" and names the difficulty, "to descend to fixed heights"; no proof of either half was found there. Theorem 54 is at fixed heights and averaged over the starting point; the upper half remains open |
| a criterion for positive density of a predecessor set | `d(P(a)) >= (2/(a ln(4/3))) limsup 3^n P(Syrac(Z/3^n) = a mod 3^n)` for `a` not on a cycle, and with the constant `1/(2 ln(4/3))` for `a = 1`: Corollary 52 of `notes/window-mixing.md` (independently reviewed) | Pratiher (arXiv:1608.03600v8, Section 7, read) has the two-sided approximation `d(P(a)) ~ (2/(a ln(4/3))) h(a)` as a heuristic consequence of a conjecture, and says it cannot hold literally; the proved one-sided form was not found there; Wirsching's criterion, known to me only from the opening sections of Tavares' preprint, asks for bounds on the single counts; the positive lower density itself is claimed by Mazur (not read) |
| an upper bound for the density of a single predecessor set | `d(P(a)) <= C_A (log(m(a) + 1))^{-A}` for every single `a`, with `m(a)` the least number whose orbit contains `a`; asymptotically `limsup d(P(a)) <= d(D)` (Theorem 58); given Mazur, `d(P(a)) -> 0` is equivalent to the absence of unbounded orbits: Theorem 64 and Corollaries 65, 66 of `notes/window-mixing.md` (reviewed independently) | stated as open (a matching upper bound for the means of `a h(a)`) in a preprint on predecessor densities of the maps `T_{3,c}` (Preprints.org 202610.2552, summaries only; the host is not reachable from here) |
| existence of the density of the tree of 1 | Theorem 32 of `notes/window-mixing.md` | Leen, as quoted by Petojević and Tamura (not read) |
| a rate for the convergence to the density of an invariant set | `C (log x)^{-1/28.6}`, uniform in the set: Theorem 41 of `notes/window-mixing.md`; in Theorems 43 and 44 there, the exponent 0.0375, and `C_m (log x)^{-m/2}` for the proportion averaged `m` times over a binary digit | asked for in Problem 14.6 of Petojević and Tamura (read); no rate found in what was read |
| equal shares of an invariant set in residue classes | modulo `3^k` with the rate `(log x)^{-A}`: Theorem 38 of `notes/window-mixing.md` | all moduli up to `x^kappa`, rate `(log x)^{-1/2}`: Petojević and Tamura, Theorem 12.40 (read); a better rate is their open Problem 14.6 |
| positive density of the tree of 1 | not reachable here: every bound is void at `2^71` | Mazur, *Explicit positive-density convergence in logarithmic time* (read; counting steps and arithmetic checked, not every estimate; explicit tower-size constants; Lean formalization, not compiled here) |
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
   (`src/descent_bound2.py`): the elementary method has content down to about `2^500` for
   1000-bit starts and `2^560` for 10000-bit starts, and never near `2^71`.
3. **Papers still to read**: Shaik's (to compare its transport lemma with Lemma 7 and
   Corollary 2 here), Sections 8.1 and 8.3 of Mazur's paper (the explicit constants;
   Sections 2 to 7 have been checked), a compiled check of its Lean development, the
   preprint of Luo, Kolpakov and al-Jammas (its abstract describes the route of
   `notes/window-mixing.md`: ternary mixing transferred to integers in long intervals),
   and Leen's two preprints. They are not on arXiv and not
   reachable from this environment; placing the PDFs in the repository would let a later
   session check them against the notes. Petojević and Tamura has been read (above).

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
- [Tavares, arXiv:2608.27617](https://arxiv.org/abs/2608.27617)
- [Simons, arXiv:2205.10582](https://arxiv.org/abs/2205.10582)
- [ouroboros-natural-density (Lean; cites the natural-density preprints)](https://github.com/mathdiscoveries/ouroboros-natural-density)
