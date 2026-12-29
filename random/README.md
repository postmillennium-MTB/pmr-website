# STOCHASTIC_OS V7 — model details

Companion document for [`/random/`](https://www.postmillenniumrenaissance.com/random/), the
Post Millennium Renaissance randomness lab. It records, for every model in the tool, **what it is,
the formula and parameters the code uses, where it came from, and how well that has been checked**, so
that anyone can trace a model back to its origin and re-check it.

> **Status: working draft.** Citations were assembled from memory and from a research pass that opened
> few primary papers. Treat every entry as a pointer to the literature, not as an authority. The confidence tags below say how far each claim has been checked. The disclaimer is at the bottom.

## How to read the confidence tags

| Tag | Meaning |
|---|---|
| **[N]** | **Numerically verified in this build.** A test was run against a published reference value or a theoretical identity (for example Mersenne Twister's first outputs, a copula's Kendall τ). It checks that *the code does what the formula says*; it does not check the citation. |
| **[V]** | **Verified against a source** (web page or paper abstract) during the research pass. The URL is given where a page was used. **[V] (citation)** is narrower: the authors, title, journal, volume and pages match the publisher's record, but the paper itself was not opened. |
| **[R]** | **Recalled** from the literature, not re-checked. Verify the citation and the constants before relying on them. |

A line with no tag has not been checked at all.

## Contents

1. [Conventions used by the tool](#conventions-used-by-the-tool)
2. [Randomness & Chaos generators](#randomness--chaos-generators)
3. [Strange attractors](#strange-attractors)
4. [Core 2 — the Formula Blender](#core-2--the-formula-blender)
5. [Core 3 — the Algorithmic Forge](#core-3--the-algorithmic-forge)
6. [Core 4 — the 3-D viewer](#core-4--the-3-d-viewer)
7. [Core 5 — the Convergence Race](#core-5--the-convergence-race)
8. [Guided tour](#guided-tour)
9. [Share links](#share-links)
10. [Copulas](#copulas)
11. [Financial stochastic processes](#financial-stochastic-processes)
12. [Related resources](#related-resources)
13. [Shared numerical methods](#shared-numerical-methods)
14. [Verification log](#verification-log)
15. [Not yet included](#not-yet-included)
16. [Adding a model](#adding-a-model)
17. [Disclaimer](#disclaimer)
18. [License](#license)

## Conventions used by the tool

- Every model draws **1,500 points** (three maps can switch to 500,000: see *High density* below). Scatter models plot `(x, y)`; "line" models plot a time series.
- **Core** models are always listed. **Advanced** models (marked ⚙ below) are hidden until switched on in
  the Core 1 "Advanced models" menu.
- A **dial** is a 0–100 % slider that moves one real parameter between two end values; the real value
  is printed beside it. The slider starts at the "classic" (published or textbook) value.
- Advanced stochastic models use a **seeded** random stream, so moving a dial changes only the
  parameter, not the random draws. The "Re-roll" buttons change the seed.
- Copula models are on **uniform margins** natively, except two: the Gaussian copula is generated with standard-normal margins and the Student-t copula with t₄ margins (both use the textbook "correlated normals" construction). "Normal margins" maps the others to standard normal
  (probit) and puts all active copulas on one shared axis range so tails can be compared directly.
- Parameter values are **illustrative teaching values**, not calibrated to any market, unless noted.
- Every strange-attractor model has at least one dial. Most 3-D flows also have an **Orbit length** dial (0.25×–4×), which scales how much of the trajectory the 1,500 points cover.
- **Re-roll** picks a new random start. For the two models whose orbit is deterministic from a fixed start (Halvorsen, Tinkerbell) it instead picks a different stretch of the same orbit, so the picture still changes.
- **Core 2** (blender), **Core 3** (forge) and **Core 4** (3-D viewer) are described below.
- **On by default in Core 1:** Math.random and the Halton Sequence (random next to evenly spread). It was five models; a busy first view was hard to read. Core 2 starts with Logistic (A) and Lorenz (B).
- **Core 1 layouts:** *Side by side* (the default) draws one labelled mini-plot per ticked model, each with its own axis range printed underneath. *Overlay* stacks them in one frame; each scatter model then gets its own dot shape (circle, square, triangle, diamond, plus, bar) and, for the first six layers, a color from the `OVERLAY_COLORS` list instead of the model's own color, unless the visitor picked a color for that model: a pick always wins, in every view. The swatches in the model list always show the color being plotted. Those six were picked by search and checked against the plot background with all 15 pairs: worst pair ΔE 24.1 for normal vision and 12.6 under simulated color-blindness (limits 15 and 8), all at least 4.6:1 contrast. A visitor's own pick is outside that check. A seventh and later layer keeps its own color and repeats a shape; the note under the plot then suggests Side by side, where every model has its own labelled plot. The models' own colors (used in Side by side and Core 4) are identity hints only: checked pairwise, 24 of the 105 pairs among the 15 Core models fall below the limits, so they are never the only cue. In Overlay every model is stretched to fill the frame, so positions are not on a common scale (the plot says so), except copulas under "Normal margins", which share one range.
- **High density:** a switch in Core 1, off by default and shown only while Clifford, de Jong or Hopalong is ticked. It runs the same map from the same start for **500,000 steps** instead of 1,500, counts how many land on each pixel, and draws the count as brightness on a log scale: one hue, turning white where the path goes most often. The 99.5th-percentile pixel is full brightness, so brightness compares places *within* one picture, not between pictures. The caption under the plot gives the number of dots.
  - Where the orbit visits only a few spots or a thin loop, a density picture would look empty, so the ordinary dots are drawn and the caption says so. That happened at 18 of 120 random dial settings for Clifford, 9 of 120 for de Jong and 3 of 120 for Hopalong.
  - It works in Side by side and for a single model in Overlay. Overlay with several models keeps ordinary dots, because the marker shapes are what tell the layers apart there. Core 2 always uses 1,500 points.
  - On a slow device a dial drag shows an 80,000-dot draft, and the full picture follows when the dial rests.
- **Legend and single-out:** a chip per plotted model sits above the plot. Tap a chip (or a mini-plot) to single that model out: alone at full size in Side by side, with the others dimmed in Overlay. Tap again to return.
- **Plain-English note:** every model has a one-sentence `note` in the `MODELS` registry, shown under the Core 1 plot for the model ticked or tapped last. The notes are summaries of the entries below; this file stays the reference.
- **Middle-Square switch:** shown only while Middle-Square is ticked in Core 1 or selected in Core 2.
- **Jump links and subtitles:** the links under the page title, the sentence under each panel title and the share buttons come from the `CORES` registry.
- **Collapsible panels:** Cores 2 to 5 each have a chevron button in the header that folds the panel down to its title bar. Panels start open every visit; the state is not remembered.
- **Page layout:** the *Add financial stochastic models…* button sits at the bottom of the page, just above the legal disclaimer.

---

## Randomness & Chaos generators

### Core models

#### Math.random (browser PRNG)
- **What:** the generator built into the browser. In Chrome/V8 it has been xorshift128+ since V8 4.9.41 (Chrome 49); before that it used an older, weaker generator (its exact type was not confirmed here). The V8 blog notes that Firefox and Safari also moved to xorshift128+; seeding and implementation differ, so the *exact* stream still differs by browser. **[V]** <https://v8.dev/blog/math-random>
- **Origin:** xorshift128+ — S. Vigna, "Further scramblings of Marsaglia's xorshift generators", *J. Comput. Appl. Math.* 315 (2017); arXiv:1404.0390. **[V]** (citation)
- **In the tool:** `Math.random()` for both coordinates. No parameters.

#### Linear Congruential (LCG)
- **Formula:** `x' = (a·x + c) mod m`, with `a = 1664525`, `c = 1013904223`, `m = 2³²`.
- **Origin:** D. H. Lehmer, "Mathematical methods in large-scale computing units" (1951) 141–146; constants from *Numerical Recipes in C* (Press et al., 2nd ed., 1992). **[V]** (citation) Constants listed in the LCG parameter table at <https://en.wikipedia.org/wiki/Linear_congruential_generator> **[V]**.
- **Shows:** points from successive outputs fall on a lattice of lines (Marsaglia 1968); the Core 3 "Algorithmic Forge" makes this visible as the state is shrunk.
- **Check:** the multiply stays below 2⁵³, so double arithmetic is exact.

#### Middle-Square (Von Neumann)
- **Formula:** square a 6-digit state, pad to 12 digits, keep the middle six: `x' = ⌊x²/10³⌋ mod 10⁶`.
- **Origin:** John von Neumann, c. 1946, described in "Various techniques used in connection with random digits", *Monte Carlo Method*, NBS Applied Mathematics Series 12 (1951), pp. 36–38. **[V]**
- **Known flaw, reproduced here:** from the textbook seed 123456 the sequence reaches the fixed point **625000** after 145 steps (625000² = 390625000000, whose middle six digits are 625000) and stays there. **[N]**
- **Switch:** *Reseed*, *Reseed + report* and *Pure* modes control what the tool does on collapse (see the in-page help).

#### Xorshift Engine
- **Formula:** xorshift32 — `x ^= x<<13; x ^= x>>>17; x ^= x<<5`.
- **Origin:** G. Marsaglia, "Xorshift RNGs", *J. Statistical Software* 8(14), 2003. **[V]** (citation) The (13, 17, 5) triplet matches the reference code shown on Wikipedia. **[V]**

#### Logistic Map (Chaos)
- **Formula:** `x' = r·x·(1−x)`, `r = 3.99`.
- **Origin:** R. M. May, "Simple mathematical models with very complicated dynamics", *Nature* 261, 459–467 (1976). **[V]** (citation)
- **Shows:** deterministic chaos in one variable; plotted against index so structure is visible.

#### Halton Sequence (Low-Disc.)
- **Formula:** van der Corput radical inverse in bases 2 and 3 for `(x, y)`.
- **Origin:** J. H. Halton, *Numerische Mathematik* 2 (1960) 84–90. **[V]** (citation)
- **Shows:** even coverage with no clumps, unlike pseudo-random points.

### Advanced models ⚙

#### ⚙ RANDU (IBM, 15 planes) — dial: viewing angle
- **Formula:** `x' = 65539·x mod 2³¹`. Consecutive triples satisfy `x_{n+2} = 6x_{n+1} − 9x_n (mod 2³¹)`, so `9x − 6y + z` is an integer and the triples lie on 15 planes.
- **Origin:** IBM System/360 Scientific Subroutine Package (1960s). G. Marsaglia, "Random numbers fall mainly in the planes", *PNAS* 61(1) (1968) 25–28. **[V]** (citation) Summary of the 15 planes: <https://en.wikipedia.org/wiki/RANDU> **[V]**
- **In the tool:** each triple is projected to 2-D. At 0° the view is edge-on to the planes, so they show as 15 vertical lines; at 90° the structure is hidden. **[N]** (15 distinct plane offsets counted).
- **Note:** the "truly horrible" remark often attributed to Knuth is second-hand.

#### ⚙ Sobol Sequence (2-D)
- **Formula:** base-2 digital net; point *n* from the Gray code of *n* and direction numbers. Dimension 1 is the van der Corput sequence; dimension 2 uses the primitive polynomial `x+1` with `m₁ = 1`, `m_i = 2m_{i−1} ⊕ m_{i−1}`.
- **Origin:** I. M. Sobol', *USSR Comput. Math. Math. Phys.* 7(4) (1967) 86–112 **[V]** (citation); direction numbers: S. Joe & F. Y. Kuo, *SIAM J. Sci. Comput.* 30(5) (2008) 2635–2654 **[V]** <https://web.maths.unsw.edu.au/~fkuo/sobol/>
- **Check:** first points `(0,0) (0.5,0.5) (0.75,0.25) (0.25,0.75) (0.375,0.375)` match the standard sequence. **[N]**
- **Finance link:** quasi-Monte Carlo in high-dimensional pricing — Paskov & Traub, *J. Portfolio Management* 22(1) (1995), pp. 113 ff. (CMO valuation, dimension up to 360), pp. 113–120, DOI 10.3905/jpm.1995.409541. **[V]** <https://www.cs.columbia.edu/~traub/html/body_finderpublications.html>. The advantage depends on effective dimension; it should not be quoted for a 2-D toy.

#### ⚙ R2 Sequence (golden-ratio lattice)
- **Formula:** `x_n = {s₀ + n/φ₂}`, `y_n = {s₀ + n/φ₂²}`, `φ₂ = 1.32471795724…` (the plastic number, real root of `x³ = x + 1`), so `α₁ = 0.7548776662466927`, `α₂ = 0.5698402909980532`.
- **Origin:** M. Roberts, "The unreasonable effectiveness of quasirandom sequences" (2018), extremelearning.com.au. **[R]** (page could not be read in the research pass).
- **Check:** constants recomputed from the plastic-number definition. **[N]**

#### ⚙ Fibonacci Lattice
- **Formula:** rank-1 lattice, `(x_i, y_i) = ((i+½)/F_k, {i·F_{k−1}/F_k})` with `F_k = 1597`, `F_{k−1} = 987`; the first 1,500 of 1,597 points are drawn.
- **Origin:** lattice rules — H. Niederreiter, *Random Number Generation and Quasi-Monte Carlo Methods*, SIAM (1992). **[V]** (citation)
- **Shows:** the best 2-D lattice; the opposite of RANDU's bad lattice.

#### ⚙ Wichmann–Hill (3 combined LCGs)
- **Formula:** `x' = 171x mod 30269`, `y' = 172y mod 30307`, `z' = 170z mod 30323`; output `{x/30269 + y/30307 + z/30323}`.
- **Origin:** B. A. Wichmann & I. D. Hill, "An efficient and portable pseudo-random number generator" (Algorithm AS 183), *Applied Statistics* 31(2) (1982) 188–190. **[V]** (constants per <https://en.wikipedia.org/wiki/Wichmann%E2%80%93Hill>)
- **Check:** output mean 0.499 over 100,000 draws. **[N]**

#### ⚙ Mersenne Twister (MT19937)
- **Formula:** 624-word state, recurrence with `m = 397`, matrix constant `0x9908B0DF`, standard tempering; default seed 5489. Period 2¹⁹⁹³⁷ − 1.
- **Origin:** M. Matsumoto & T. Nishimura, "Mersenne Twister", *ACM TOMACS* 8(1) (1998) 3–30. **[V]** <https://en.wikipedia.org/wiki/Mersenne_Twister>
- **Check:** first three 32-bit outputs for seed 5489 are `3499211612, 581869302, 3890346734`, reproduced here by a from-scratch C implementation of the reference algorithm (`mt19937ar` initialisation, twist and tempering) and by NumPy's `RandomState(5489)`. **[N]**
- **Note:** looks like noise on a scatter plot; the lesson is that "looks random" is not the test. Known to fail some TestU01 linear-complexity tests and to be predictable from 624 outputs. **[V]**

#### ⚙ PCG32 (permuted LCG)
- **Formula:** 64-bit LCG state with multiplier `6364136223846793005`, output permutation XSH-RR (xorshift-high then random rotate), 32-bit output. Seeded `(42, 54)`.
- **Origin:** M. E. O'Neill, "PCG: A Family of Simple Fast Space-Efficient Statistically Good Algorithms for Random Number Generation", Harvey Mudd College tech. report HMC-CS-2014-0905 (2014). **[V]** <https://www.pcg-random.org/> Seed recovery from ~512 bytes of output: Bouillaguet et al. (2020). **[V]**
- **Check:** first six outputs for seed `(42, 54)` are `a15c02b7 7b47f409 ba1d3330 83d2f293 bfa4784b cbed606e`, matching the published demo output as recalled — confirm against pcg-random.org. **[N]**
- **Cost:** BigInt arithmetic; about 3,000 draws per render is fine.

#### ⚙ Chirikov Standard Map — dial: kick strength *K*
- **Formula:** `p' = p + K sin θ`, `θ' = θ + p'`, both mod 2π. Ten orbits from spread-out starts. This map is area-preserving (conservative), so it has *no attractor*; that is why it is listed here and not under Strange attractors.
- **Origin:** B. V. Chirikov, "A universal instability of many-dimensional oscillator systems", *Physics Reports* 52(5) (1979) 263–379. **[V]** (citation). Last invariant curve breaks near `K ≈ 0.9716` (J. M. Greene, *J. Math. Phys.* 20 (1979) 1183). **[V]** (citation)
- **Check:** the range of *p* along one orbit grows monotonically with *K* (0.37 at K = 0.2, 1.24 at K = 1, 11 at K = 3). **[N]**

#### ⚙ Gingerbreadman Map — dial: starting x
- **Formula:** `x' = 1 − y + |x|`, `y' = x`. Area-preserving and piecewise linear; it has no attractor, so *where the orbit starts* decides the picture. The dial is `x₀` with `y₀ = 0` (−0.35 to 1; classic −0.1).
- **Origin:** R. L. Devaney, "A piecewise linear model for the zones of instability of an area-preserving map", *Physica D* 10 (1984) 387–393. **[V]** (citation)
- **Check:** from `x₀` between −0.3 and −0.1 the orbit visited about 800 distinct points among 1,500 (the gingerbread-man-shaped chaotic sea); from `x₀` = 0.2–0.7 it stayed on a 6-point island, from 0 and 1 on a 3-point island. **[N]** (The Lyapunov estimate is unreliable for this non-smooth map and was not used.)

#### ⚙ Double Pendulum (lower-bob path) — dials: release angle, orbit length
- **Formula:** two equal masses on two equal rigid arms (`m = L = 1`, `g = 9.81`), state `[θ₁, θ₂, ω₁, ω₂]` from the Lagrangian: with `Δ = θ₁ − θ₂` and `D = 3 − cos 2Δ`, `θ₁'' = [−3g sin θ₁ − g sin(θ₁ − 2θ₂) − 2 sin Δ (ω₂² + ω₁² cos Δ)] / D` and `θ₂'' = [2 sin Δ (2ω₁² + 2g cos θ₁ + ω₂² cos Δ)] / D`. Plotted: the path of the lower bob. Both arms are released from rest at the dial angle (10°–170°; 120° default). RK4, step 0.002.
- **Origin:** textbook mechanics; chaos in the double pendulum: T. Shinbrot, C. Grebogi, J. Wisdom & J. A. Yorke, "Chaos in a double pendulum", *Am. J. Phys.* 60(6) (1992) 491–499. **[V]** (citation)
- **Check:** relative energy drift over 30 s was 1.2×10⁻² at step 0.02, 3×10⁻⁴ at 0.01, 2×10⁻⁵ at 0.005 and **1.7×10⁻⁷ at 0.002 (used)**. A one-part-in-10⁸ perturbation of the release angle stayed at about 10⁻⁸ for release angles up to 75° (regular) and grew to order 1 within about 20 s from 90°, and within 10 s from 120° and above (chaotic). **[N]** An earlier test of this system failed because of a wrong denominator (`2 − cos 2Δ` instead of `3 − cos 2Δ` for equal masses); the energy test is what caught it.
- **Re-roll** nudges the first arm by up to 10⁻⁴ rad; in the chaotic regime that gives a visibly different path, while in the regular regime the pattern is nearly unchanged (as it should be).

#### ⚙ Logistic Bifurcation Diagram — dial: zoom (left edge *r*)
- **Formula:** `x' = r·x·(1 − x)` for 1,500 values of *r* running evenly from the left edge to 4. Each column starts at a random `x` in 0.2–0.8, runs 1,000 settling steps plus up to 64 random extra ones, and plots one point `(r, x)`. The extra steps make every branch of a cycle appear. The dial moves the left edge from 2.5 to 3.8 (classic 2.8).
- **Origin:** R. M. May, "Simple mathematical models with very complicated dynamics", *Nature* 261 (1976) 459–467 **[V]** (citation); the universal doubling cascade: M. J. Feigenbaum, "Quantitative universality for a class of nonlinear transformations", *J. Stat. Phys.* 19 (1978) 25–52 **[V]** (citation). The splits at `r = 3` and `1 + √6 ≈ 3.449` <https://www.dam.brown.edu/people/menon/apma2210/lec1.pdf> and the 3-cycle from `1 + √8 ≈ 3.828` <https://en.wikipedia.org/wiki/Logistic_map>. **[V]**
- **Check:** below `r = 2.95` every point equals the fixed point `1 − 1/r`, and for `r` = 3.05–3.43 one of the two exact period-2 values, to 2×10⁻¹⁵ (49 % on the upper branch). Counting the long-run values gives 1 at r = 2.9, 2 at 3.2 and 3.44, 4 at 3.46 and 3.5, chaos at 3.82, 3 at 3.835, chaos at 3.9. **[N]**
- **Note:** columns just past a split settle slowly, so a few points there sit slightly off the curve.

#### ⚙ Poisson-Disk Sampling (blue noise) — dial: minimum gap
- **Formula:** dart throwing in the unit square: a uniform random dart is kept only if no earlier dart is closer than `d`, until 1,500 are kept. `d` is given as a share of `√(2/(√3·n))`, the spacing of a triangular lattice of `n` points in a unit square (the tightest possible, ignoring the edges). Dial 0–72 % (classic 68 %); 0 is plain random darts. A grid makes the neighbor search fast.
- **Origin:** R. L. Cook, "Stochastic sampling in computer graphics", *ACM Trans. Graphics* 5(1) (1986) 51–72 **[V]** (citation). The cells of the primate eye's retina are spaced in a similar way: J. I. Yellott, "Spectral consequences of photoreceptor sampling in the rhesus retina", *Science* 221 (1983) 382–385 **[V]** (citation; that reading is recalled **[R]**). The faster method usually used today is R. Bridson, "Fast Poisson disk sampling in arbitrary dimensions", SIGGRAPH 2007 Sketches **[V]** <https://www.cs.ubc.ca/~rbridson/docs/bridson-siggraph07-poissondisk.pdf>; it is not the one used here.
- **Why the dial stops at 72 %:** darts alone jam when about 54.7 % of the area is covered <https://en.wikipedia.org/wiki/Random_sequential_adsorption> **[V]**, which works out to `√(0.547/0.9069) ≈ 78 %` of the lattice spacing.
- **Check:** the smallest gap measured over six seeds was never below the requested one at 30, 50, 68 and 72 % (0.3002, 0.5000, 0.6801, 0.7201), always with 1,500 points, in 2–4 ms. **[N]**

#### ⚙ Lévy Flight — dial: tail index *α*
- **Formula:** a 2-D walk; each step has a uniform random direction and a Pareto length `L = U^(−1/α)`, so `P(L > ℓ) = ℓ^(−α)` for `ℓ ≥ 1`. Dial from α = 4 (close to an ordinary random walk) to 1.1; classic 1.5. For `α ≤ 2` the step length has infinite variance.
- **Origin:** named by B. Mandelbrot after Paul Lévy <https://en.wikipedia.org/wiki/L%C3%A9vy_flight> **[V]**; α = 1.5 is a common illustration, not a published set. **[R]** Whether foraging animals really move this way is **disputed**: G. M. Viswanathan et al., *Nature* 401 (1999) 911–914, argued it can be an optimal search; A. M. Edwards et al., *Nature* 449 (2007) 1044–1048, re-examined the albatross, bumblebee and deer data and rejected it. **[V]** (citations and summaries). The tool makes no claim about animals.
- **Check:** share of steps longer than 5 over 60,000 steps: 0.0879 against 0.0894 at α = 1.5, 0.0393 against 0.0400 at α = 2, 0.0016 against 0.0016 at α = 4. Tail index estimated back from the steps: 1.105, 1.507, 2.010 and 4.019 for 1.1, 1.5, 2 and 4. **[N]**

#### ⚙ Fractal Terrain Profile (fBm) — dial: roughness (Hurst *H*)
- **Formula:** fractional Brownian motion `B_H`: Gaussian, with `Var[B_H(t) − B_H(s)] = |t − s|^(2H)`. Sampled **exactly** at 1,500 even steps: each increment is drawn from its true distribution given all the earlier ones (Durbin–Levinson recursion). Dial from H = 0.95 (smooth) to 0.15 (jagged); classic 0.8; `H = 0.5` is an ordinary random walk.
- **Origin:** B. B. Mandelbrot & J. W. Van Ness, "Fractional Brownian motions, fractional noises and applications", *SIAM Review* 10(4) (1968) 422–437 **[V]** (citation). Sampler: see [Shared numerical methods](#shared-numerical-methods).
- **Check:** correlation of neighboring increments over 160 runs of 400 points: −0.382, −0.001, 0.511 and 0.863, against the exact `2^(2H−1) − 1` = −0.384, 0, 0.516 and 0.866 for H = 0.15, 0.5, 0.8 and 0.95. The variance of the end point was 0.99–1.22 times `n^(2H)` (sampling error with 160 runs is about ±11 %, so the 1.22 at H = 0.15 is two standard errors high). **[N]**
- **Note:** a teaching picture, not a survey. The height is stretched to fill the plot, so compare shapes, not climbs; real trails and mountains are shaped by erosion, which this leaves out.

#### ⚙ Hopalong (Martin Map) — dials: parameter *a*, parameter *c*
- **Formula:** `x' = y − sign(x)·√|b·x − c|`, `y' = a − x`, with `b = 1`; classic `a = 0.4`, `c = 0`; dials on *a* (0.1–2) and *c* (0–2). The orbit starts within 0.025 of the origin and Re-roll moves that start.
- **Why there is no *b* dial:** *b* only rescales the picture: the orbit for `(a, b, c)` is `b` times the orbit for `(a/b, 1, c/b²)`.
- **Origin:** found by Barry Martin (Aston University) and popularized by A. K. Dewdney's "Computer Recreations" column, *Scientific American* 255(3) (September 1986) 14–23. **[V]** <https://hkopp.github.io/2021/05/hopalongs> and the publisher's record of the column (not opened). `a = 0.4, b = 1, c = 0` is a commonly used set, recalled. **[R]**
- **Check:** the area-preserving property (Jacobian determinant 1) held to 4×10⁻¹⁰ at about 2,000 random points, so this map has **no attractor** and is listed here, not under Strange attractors. The *b* rescaling held to 3×10⁻¹⁵. Over the dial range and 40 starts no point went further than 19.7 from the origin in 1,500 steps. **[N]**
- **High density shows a larger figure**, because with no attractor the orbit keeps wandering outward: 500,000 steps reach places that 1,500 do not.


## Strange attractors

Systems whose long-run behavior settles onto a bounded set with fractal structure (a *strange attractor*). Plotted as a scatter of the orbit or a line along it. Each has a dial that moves one parameter through its regimes (for example from regular motion to chaos, or from a thin to a wide attractor).

### Core models

#### Hénon Map (Strange Attractor) — dials: contraction *b* ("Attraction"), parameter *a*
- **Formula:** `x' = 1 − a·x² + y`, `y' = b·x`, `a = 1.4`, `b = 0.30` (dials: *b* 0.02–0.31; *a* 0.8–1.42).
- **Dial *a*:** at `b = 0.30` the orbit period-doubles as *a* rises: 2 points at a = 0.85, 4 at 1.0, then chaos from about 1.1, a periodic window near 1.3 (7 points), and full chaos at 1.4. **[N]** The attractor disappears at about `a = 1.43` (all 50 test starts escaped), so the dial stops at 1.42. **[N]**
- **Origin:** M. Hénon, "A two-dimensional mapping with a strange attractor", *Commun. Math. Phys.* 50 (1976) 69–77. **[V]** (citation)
- **Check:** at `a = 1.4` the attractor exists up to `b ≈ 0.31`; at 0.315 about 83 % of starting points escaped to infinity in a test, so the dial stops at 0.31. **[N]**

#### Lorenz Attractor (x–z) — dials: dissipation *β* ("Attraction"), heating *ρ*, orbit length
- **Formula:** `x' = σ(y−x)`, `y' = x(ρ−z)−y`, `z' = xy−βz`; `σ = 10`, `ρ = 28`, `β = 8/3` (dials: *β* 0.5–6; *ρ* 10–45). RK4, step 0.01.
- **Dial *ρ*:** the orbit spirals into a fixed point for small *ρ* (last-300-point spread of 0 at ρ = 12, 0.3 at 20) and becomes chaotic from about ρ = 24 (spread 8 at 24, 32 at 28). **[N]** The textbook threshold for sustained chaos at σ = 10, β = 8/3 is `ρ ≈ 24.74` **[V]** (<https://en.wikipedia.org/wiki/Lorenz_system>); just below it the motion is a long chaotic transient.
- **Origin:** E. N. Lorenz, "Deterministic nonperiodic flow", *J. Atmos. Sci.* 20 (1963) 130–141. **[V]** (citation)
- **Check:** with these values the nontrivial fixed points become stable near `β ≈ 3.2`, so at the strong end of the dial the chaos dies and the orbit spirals into a single point; in a test the last 200 points had zero spread at β = 6. **[N]**

### Advanced models ⚙

#### ⚙ Rössler Attractor (x–y) — dials: control parameter *c*, spiral parameter *a*, orbit length
- **Formula:** `x' = −y − z`, `y' = x + a·y`, `z' = b + z(x − c)`; `a = b = 0.2`, `c = 5.7` (dials: *c* 2.5–9; *a* 0.1–0.35). RK4, step 0.02.
- **Dial *a*:** at `c = 5.7` the Lyapunov estimate is ≈ 0 (regular loop) for `a = 0.1–0.15` and positive (chaos) from 0.2. **[N]**
- **Origin:** O. E. Rössler, "An equation for continuous chaos", *Phys. Lett. A* 57(5) (1976) 397–398. **[V]** (citation); the classic parameters are **[R]**.
- **Shows:** a single loop at small *c*, period-doubling, then chaos near 5.7. In a test, *c* = 2.5 gave one peak per loop and *c* = 3.5 gave two. **[N]**

#### ⚙ Thomas Attractor (x–y) — dial: damping *b*
- **Formula:** `x' = sin y − b·x`, `y' = sin z − b·y`, `z' = sin x − b·z`; default `b = 0.19` (dial 0.02–0.35). RK4, step 0.05.
- **Origin:** R. Thomas, "Deterministic chaos seen in terms of feedback circuits", *Int. J. Bifurcation Chaos* 9(10) (1999) 1889–1905. **[V]** Thresholds: Hopf at `b ≈ 0.32899`, chaos onset at `b ≈ 0.208186`, conservative at `b = 0` <https://en.wikipedia.org/wiki/Thomas%27_cyclically_symmetric_attractor> **[V]**
- **Check:** spread of the last 2,000 steps was 0 at `b = 0.35` (sink), small at 0.28 (limit cycle), large at 0.19 and 0.05 (chaos / wandering). **[N]**

#### ⚙ Ikeda Map (spiral attractor) — dial: dissipation *u*
- **Formula:** `x' = 1 + u(x cos t − y sin t)`, `y' = u(x sin t + y cos t)`, `t = 0.4 − 6/(1 + x² + y²)`; `u = 0.9` (dial 0.6–0.99).
- **Origin:** K. Ikeda, *Opt. Commun.* 30(2) (1979) 257–261 **[V]**; K. Ikeda, H. Daido & O. Akimoto, "Optical turbulence: chaotic behavior of transmitted light from a ring cavity", *Phys. Rev. Lett.* 45 (1980) 709–712 **[V]** (citation) (all three authors confirmed). Textbook values of *u* vary between 0.9 and 0.918 — **[R]**, unverified.

#### ⚙ Chen Attractor (x–z) — dial: control parameter *c*
- **Formula:** `x' = a(y − x)`, `y' = (c − a)x − xz + cy`, `z' = xy − bz`; `a = 35`, `b = 3`, `c = 28` (dial 20–28.4). RK4, step 0.002.
- **Origin:** G. Chen & T. Ueta, "Yet another chaotic attractor", *Int. J. Bifurcation Chaos* 9(7) (1999) 1465–1466. **[V]** (citation) `a = 35, b = 3, c = 28` as quoted in <https://arxiv.org/abs/1101.4262> **[V]**. Described as a dual of the Lorenz system (not topologically equivalent); chaos for `c ∈ [20, 28.4]` is recalled. **[R]**
- **Check:** the largest Lyapunov exponent estimate was positive at every sampled `c` from 20 to 28.4 (0.60 at c = 20, 1.34 at c = 28). **[N]**

#### ⚙ Aizawa Attractor (x–z) — dial: offset *b*
- **Formula:** `x' = (z − b)x − dy`, `y' = dx + (z − b)y`, `z' = c + az − z³/3 − (x² + y²)(1 + ez) + fz x³`; `a = 0.95`, `b = 0.7`, `c = 0.6`, `d = 3.5`, `e = 0.25`, `f = 0.1` (dial on *b*, 0.6–0.9). RK4, step 0.01.
- **Origin:** the system is W. F. Langford's: MathWorld lists it as the Langford system, citing "Numerical studies of torus bifurcations" in *Numerical Methods for Bifurcation Problems* (Birkhäuser, 1984), pp. 285–295, and notes that the Aizawa attribution is questioned (Fleurantin & Mireles James, 2020). The equations above match MathWorld's form, and `a = 0.95, b = 0.7, c = 0.6, d = 3.5, e = 0.25, f = 0.1` is MathWorld's chaotic example. **[V]** <https://mathworld.wolfram.com/LangfordSystem.html> The tool keeps the name "Aizawa" because that is how the system is usually labelled on graphics sites.
- **Check:** below `b ≈ 0.58` the orbit collapses to a fixed point (z range of zero); near 0.7 the Lyapunov estimate was small and positive (≈ 0.10); at 0.8 and above it was ≈ 0 (regular motion). **[N]** So "chaotic" here means weakly chaotic; the picture is mainly a sphere with a tube through it.

#### ⚙ Chua Double Scroll (x–z) — dials: gain α, coupling β, orbit length
- **Formula:** `x' = α(y − x − g(x))`, `y' = x − y + z`, `z' = −βy`, with `g(x) = m₁x + ½(m₀ − m₁)(|x+1| − |x−1|)`; `β = 28`, `m₀ = −8/7`, `m₁ = −5/7`, `α = 15.6` (dials: α 9–18; β 24–36). RK4, step 0.005.
- **Dial β:** at α = 15.6 the Lyapunov estimate was positive for β = 24–32 (double scroll to one-sided), ≈ 0 at 36 (a single regular scroll), and the orbit ran away at β = 20. **[N]** The dial therefore starts at 24.
- **Origin:** T. Matsumoto, "A chaotic attractor from Chua's circuit", *IEEE Trans. Circuits Syst.* 31(12) (1984) 1055–1058; L. O. Chua, M. Komuro & T. Matsumoto, "The double scroll family", *IEEE Trans. Circuits Syst.* 33(11) (1986) 1072–1118. **[V]** (citation) The dimensionless constants are the commonly quoted set, recalled. **[R]**
- **Check:** with these constants the dial moves from a point (α = 9) through loops (≈ 11) and one-sided, single-scroll chaos (α ≈ 13.5, *x* confined to 0–2.2) to the two-sided double scroll from about α = 15. **[N]**

#### ⚙ Halvorsen Attractor (x–y) — dials: damping *a*, orbit length
- **Formula:** `x' = −ax − 4y − 4z − y²`, `y' = −ay − 4z − 4x − z²`, `z' = −az − 4x − 4y − x²`; `a = 1.4` (dial 1.3–2.6). RK4, step 0.005. Fixed start `(−1.48, −1.51, 2.04)`; Re-roll discards a random number of extra steps (up to 20 time units) so each re-roll shows a different stretch of the same orbit.
- **Origin:** presented in J. C. Sprott, *Elegant Chaos* (World Scientific, 2010), where it is named after Arne Dehli Halvorsen; equations and `a = 1.4` match MathWorld and a parameter catalogue. **[V]** <https://mathworld.wolfram.com/HalvorsenSystem.html>
- **Parameter conflict, resolved numerically:** sources quote `a = 1.4` and `a = 1.89`. At `a = 1.4` the Lyapunov estimate was clearly positive (0.49 after a long transient); at `a = 1.89` it was ≈ 0, so the orbit is regular. The tool uses 1.4. **[N]** Below about `a = 1.2` the orbit ran away to infinity in a test; the tool restarts a runaway orbit instead of plotting it.

#### ⚙ Lü Attractor (x–z) — dials: control parameter *c*, orbit length
- **Formula:** `x' = a(y − x)`, `y' = −xz + cy`, `z' = xy − bz`; `a = 36`, `b = 3`, `c = 20` (dial 14–28). RK4, step 0.002.
- **Origin:** J. Lü & G. Chen, "A new chaotic attractor coined", *Int. J. Bifurcation Chaos* 12(3) (2002) 659–661. **[V]** (citation) It was introduced as the system that bridges the Lorenz and Chen attractors (Lü, Chen, Cheng & Čelikovský, "Bridge the gap between the Lorenz system and the Chen system", *Int. J. Bifurcation Chaos* 12(12) (2002) 2917–2926). **[V]** (citation) The parameter set is recalled.
- **Check:** the largest Lyapunov exponent estimate was positive for every sampled `c` from 14 to 28 (0.74 at 14, 0.22 at 18, 0.99 at 20, 3.65 at 28); at `c = 10` the orbit settled to a fixed point. **[N]**

#### ⚙ Burke–Shaw Attractor (x–z) — dials: drive *V*, orbit length
- **Formula:** `x' = −s(x + y)`, `y' = −y − s·x·z`, `z' = s·x·y + V`; `s = 10`, `V = 4.272` (dial 3–8). RK4, step 0.002.
- **Origin:** Paul Bourke's page credits the system to Bill Burke and Robert Shaw, gives `s = 10`, `V = 4.272`, and cites R. Shaw, "Strange attractors, chaotic behavior, and information flow", *Z. Naturforsch.* 36a (1981) 80–112. **[V]** <https://paulbourke.net/fractals/burkeshaw/> The paper itself was not opened, the equations on Bourke's page are an image, and other sites use different values of `V` (10 and 13), so the parameter set rests on that one page. **[R]**
- **Check:** Lyapunov estimate ≈ 0 (regular) for `V = 2–3`, positive from `V = 4` (0.48) and at the classic 4.272 (0.71); weaker between 5 and 6 (0.09) and 0.64 at 8. The orbit stayed bounded (|coordinates| < 6) across the dial for 40 random starts. **[N]**

#### ⚙ Rabinovich–Fabrikant (x–y) — dials: gain *γ*, orbit length
- **Formula:** `x' = y(z − 1 + x²) + γx`, `y' = x(3z + 1 − x²) + γy`, `z' = −2z(α + xy)`; `α = 1.1`, `γ = 0.87` (dial on *γ*, 0.7–0.87). RK4, step 0.002. Fixed start `(−1, 0, 0.5)`; Re-roll discards a random number of extra steps (up to 10 time units), so each re-roll shows a different stretch of the same orbit.
- **Origin:** M. I. Rabinovich & A. L. Fabrikant, "Stochastic self-modulation of waves in nonequilibrium media", *Sov. Phys. JETP* 50(2) (1979) 311–317. **[V]** (citation) Equations and the `(1.1, 0.87)` parameter set match <https://en.wikipedia.org/wiki/Rabinovich%E2%80%93Fabrikant_equations>. **[V]**
- **Fragile by nature:** at `α = 1.1` the Lyapunov estimate was 0.22 at `γ = 0.87`, 0.15 at 0.85 and 0.8, and ≈ 0 (regular) at 0.75 and below. With the fixed start the orbit ran away to infinity for `γ ≥ 0.9` and for `α ≤ 1.0`, and from two of the three other starting points tried, even at the classic values. The dial therefore stops at 0.87, and a runaway restarts from the fixed start. Halving the step to 0.0005 gave identical extents, so 0.002 is adequate. A second quoted set, `α = 0.14, γ = 0.10`, was only marginally chaotic in the test (0.014) and is not used. **[N]**

#### ⚙ Dadras Attractor (x–y) — dials: parameter *c*, parameter *e*, orbit length
- **Formula:** `x' = y − ax + byz`, `y' = cy − xz + z`, `z' = dxy − ez`; `a = 3`, `b = 2.7`, `c = 1.7`, `d = 2`, `e = 9` (dials: *c* 1.5–2.1; *e* 6–11.5). RK4, step 0.005. The equations match MathWorld's Dadras system. **[V]** <https://mathworld.wolfram.com/DadrasSystem.html> MathWorld's example uses `c = 4.7` (its last parameter is named *h*); several other sources use `c = 1.7`. Which of the two the 2009 paper prints was not checked, so this set is not called "the published set"; it is chaotic in the test below.
- **Origin:** S. Dadras & H. R. Momeni, "A novel three-dimensional autonomous chaotic system generating two, three and four-scroll attractors", *Phys. Lett. A* 373(40) (2009) 3637–3642. **[V]** (citation) Equation form and parameter set recalled. **[R]**
- **Check:** at this set the Lyapunov estimate was positive: 0.48 at step 0.01 and 0.41 at 0.005 (the estimate depends on the step, so treat it as "clearly chaotic", not as a precise value). Varying one parameter at a time by ±15–30 % stayed chaotic for *a*, *b* and *d*; *c* was ≈ 0 at 1.2–1.45, 0.41 at 1.7, 0.63 at 1.96 and regular (−0.84) at 2.2; *e* was 0.50 at 6.3, 0.60 at 7.7, 0.41 at 9, 0.08 at 10.4 and ≈ 0 at 11.7. **[N]**
- **A different parameter set:** the third-party viewer listed under Related resources shows the Dadras attractor with `a = 2.6, b = 2.7, c = 2.8, d = 3.0, e = 7.4`. In the equation form above that set was *not* chaotic in a test (Lyapunov estimate −2.0 at step 0.01 and −0.69 at 0.005). The site's equation form may differ from this one, so this says nothing about the site; it is the reason this tool uses the set above. **[N]**

#### ⚙ Rikitake Dynamo (x–z) — dials: damping *μ*, asymmetry *a*, orbit length
- **Formula:** `x' = −μx + yz`, `y' = −μy + (z − a)x`, `z' = 1 − xy`; `μ = 1`, `a = 5` (dials: *μ* 0.6–2.8; *a* 2–8). RK4, step 0.01.
- **Origin:** T. Rikitake, "Oscillations of a system of disk dynamos", *Math. Proc. Cambridge Philos. Soc.* 54(1) (1958) 89–105, a toy model of the reversals of the Earth's magnetic field; its chaotic behavior was recognized later (A. E. Cook & P. H. Roberts, "The Rikitake two-disc dynamo system", *Proc. Camb. Philos. Soc.* 68 (1970) 547–569). **[V]** Rikitake's own paper: **[V]** via a later reference list. Several parameter sets are quoted (for example `μ = 1, a = 5` and `μ = 2, a = 5`); both were chaotic in the test, and `μ = 1, a = 5` was used. The geomagnetic reading is an analogy, not a claim that this model describes the Earth.
- **Check:** Lyapunov estimate 0.20 at `μ = 1`, 0.14 at 1.5, 0.12 at 2, ≈ 0 (regular) at 0.5 and at 3; across `a = 2–8` (at μ = 1–2) it was 0.07–0.19. The sign of *x* flipped 21 times over the 1,500 default points. **[N]**

#### ⚙ Sprott Jerk Flow, quadratic (x–y) — dials: damping *A*, orbit length
- **Formula:** `x''' = −A·x'' + (x')² − x`, written as `x' = y`, `y' = z`, `z' = −Az + y² − x`; `A = 2.017` (dial 2.017–2.07). RK4, step 0.01. Fixed start `(−1, 0, 0)`; Re-roll discards a random number of extra steps.
- **Origin:** J. C. Sprott, "Simplest dissipative chaotic flow", *Phys. Lett. A* 228 (1997) 271–274: the equation `x‴ + A·x″ − (x′)² + x = 0` (the same system as above) with period-doubling chaos for 2.017 < A < 2.082, as listed on Sprott's pages. **[V]** <https://sprott.physics.wisc.edu/pubs/paper227.htm> <https://sprott.physics.wisc.edu/chaos/comchaos.htm> His earlier survey of 19 quadratic flows is J. C. Sprott, "Some simple chaotic flows", *Phys. Rev. E* 50(2) (1994) R647–R650 **[V]** (not checked whether this system is among them); see also *Elegant Chaos* (World Scientific, 2010). **[R]** An earlier version of this file cited the 1994 paper for this equation.
- **Check, and a warning:** the basin is tiny. From 14 other starting points (including small offsets from the origin) the orbit ran away to infinity; from `(−1, 0, 0)` it stayed bounded only for `A ≥ 2.017` (it ran away at 2.01 and below). The Lyapunov estimate was 0.054 at 2.017, 0.043 at 2.02, 0.049 at 2.03, 0.022 at 2.05 and ≈ 0 from 2.08. **[N]** The chaos is weak, and the plotted attractor is a set of nested loops; this is a famous system more than a spectacular picture.

#### ⚙ Sprott Jerk Flow, piecewise-linear (x–y) — dials: damping *A*, orbit length
- **Formula:** `x''' + A·x'' + x' − |x| + 1 = 0`, i.e. `x' = y`, `y' = z`, `z' = −Az − y + |x| − 1`; `A = 0.6` (dial 0.56–0.66). RK4, step 0.01. Only a single absolute value, no products.
- **Origin:** **not traced to a paper.** The 1997 *Phys. Lett. A* paper cited earlier is the quadratic flow above, not this one. Sprott's pages list a related single-absolute-value jerk flow, `x‴ = A·x″ − x′ + |x| − 1` (opposite sign on the *A* term), at <https://sprott.physics.wisc.edu/chaos/abschaos.htm>; candidate sources are J. C. Sprott, "Some simple chaotic jerk functions", *Am. J. Phys.* 65 (1997) 537, and Linz & Sprott, *Phys. Lett. A* 259 (1999), neither confirmed to contain this exact form. The form here was reflected through the origin (`x, y, z → −x, −y, −z`), which a test confirmed gives identical dynamics with mirrored coordinates. **[N]** The parameter window below was found numerically here; nothing was compared with a published value. **[R]**
- **Check:** Lyapunov estimate 0.064 at `A = 0.58`, 0.036 at 0.60, 0.059 at 0.62, and ≈ 0 at 0.55, 0.65 and 0.68. The orbit stayed bounded from all four starts tried for `A = 0.55–0.68` and ran away at 0.4–0.5 from some. **[N]** Weak chaos in a narrow window.

#### ⚙ Clifford Attractor — dials: *a*, *b*, *c*, *d*
- **Formula:** `x' = sin(a·y) + c·cos(a·x)`, `y' = sin(b·x) + d·cos(b·y)`; `(a, b, c, d) = (−1.4, 1.6, 1.0, 0.7)`. Dials: *a* −1.85 to −1.3, *b* 1.55–2.1, *c* 0.6–1.4, *d* 0.3–1.1.
- **Origin:** Paul Bourke's page gives the equations and `(−1.4, 1.6, 1.0, 0.7)` and says only "attributed to Cliff Pickover"; the source book was not identified. **[V]** <https://paulbourke.net/fractals/clifford/>
- **Check:** Lyapunov estimate 0.29 at the classic values; positive across the dial ranges (for example 0.39 at *a* = −1.8, 0.31 at *b* = 1.8, 0.43 at *c* = 1.3, 0.25–0.36 across *d*), ≈ 0 at *a* = −1.2, and negative at *b* = 1.2–1.4 and *c* = 0.4 (just outside the ranges). **[N]** Those were one-dial-at-a-time tests; with all four dials moved together some settings fall into a periodic window and show only a few dots. 1,500 points give a sparse picture: turn on High density for the filigree.

#### ⚙ de Jong Attractor — dials: *a*, *b*, *c*, *d*
- **Formula:** `x' = sin(a·y) − cos(b·x)`, `y' = sin(c·x) − cos(d·y)`; `(a, b, c, d) = (1.641, 1.902, 0.316, 1.525)`. Dials: *a* 1.2–2.0, *b* 1.5–2.3, *c* 0.1–1.2, *d* 1.5–1.9.
- **Origin:** Paul Bourke's page gives the equations and `(1.641, 1.902, 0.316, 1.525)`; it names *Scientific American*'s "Computer Recreations" column of July 1987 as the original source. **[V]** <https://paulbourke.net/fractals/peterdejong/> That column was written by A. K. Dewdney. **[V]** <https://www.scientificamerican.com/article/computer-recreations-1987-07/> (the column itself was not opened) An earlier version of this file tied it to Pickover's *Chaos in Wonderland*; no source for that was found.
- **Check:** Lyapunov estimate 0.28 at the classic values; 0.16–0.28 across *a*, 0.22–0.28 across *b*, 0.17–0.33 across *c*, and 0.28–0.32 across *d* from 1.525 to 1.9 (it was −0.06 at *d* = 1.4 and 0.13 at 1.2, outside the range). **[N]**

#### ⚙ Lozi Map (piecewise-linear Hénon) — dials: *a*, *b*
- **Formula:** `x' = 1 − a·|x| + y`, `y' = b·x`; `a = 1.7`, `b = 0.5` (dials: *a* 1.1–1.72; *b* 0.2–0.55).
- **Origin:** R. Lozi, "Un attracteur étrange (?) du type attracteur de Hénon", *J. Phys. (Paris) Colloq.* 39 (1978) C5-9–C5-10. **[V]** (citation)
- **Check:** at `b = 0.5` the orbit is a 2-point cycle for *a* = 1.1–1.45, a 4-point cycle at 1.5 and chaotic from about 1.55 (Lyapunov estimate 0.35 at 1.6, 0.47 at 1.7). The orbit escapes beyond a diagonal boundary: at (a, b) = (1.72, 0.55) all 40 starts stayed bounded, but at (1.72, 0.6), (1.74, 0.55) and (1.76, 0.5) all 40 escaped, so the dial ranges stop inside the safe rectangle. **[N]** An earlier version of the ranges (a to 1.74, b to 0.6) produced a degenerate picture in one corner and was caught by testing the corners.

#### ⚙ Duffing Oscillator (Poincaré section) — dial: forcing amplitude *γ*
- **Formula:** `x'' + δ·x' − x + x³ = γ·cos(ω·t)`, double-well form, `δ = 0.3`, `ω = 1.2`, `γ = 0.5` (dial 0.2–0.7). Plotted as a Poincaré section: `(x, x')` once per forcing period, after 200 periods are discarded. RK4, 80 steps per period.
- **Origin:** G. Duffing, *Erzwungene Schwingungen bei veränderlicher Eigenfrequenz und ihre technische Bedeutung* (Vieweg, 1918); the chaotic double-well case: F. C. Moon & P. J. Holmes, "A magnetoelastic strange attractor", *J. Sound Vib.* 65(2) (1979) 275–296; Y. Ueda, *J. Stat. Phys.* 20 (1979) 181–196. **[V]** (citation) The parameter set is commonly quoted, recalled. **[R]**
- **Check:** the section is 1 point at `γ = 0.2`, 2 points at 0.28, 5 points at 0.35 (a periodic window), and chaotic from about 0.4 (292 distinct points among the last 300 at 0.5). The Lyapunov estimate of the continuous flow was 0.125 at `γ = 0.5` and 0.109 at 0.6, and −0.15 at 0.28 and 0.35. **[N]**

#### ⚙ Tinkerbell Map — dials: parameter *a*, parameter *b*
- **Formula:** `x' = x² − y² + ax + by`, `y' = 2xy + cx + dy`; `a = 0.9`, `b = −0.6013`, `c = 2`, `d = 0.5`; start `(−0.72, −0.64)`; dials on *a* (0.75–0.9) and *b* (−0.45 to −0.6013). Re-roll discards a random number of extra iterations (up to 3,000), a different stretch of the same deterministic orbit.
- **Origin:** the name appears in K. T. Alligood, T. D. Sauer & J. A. Yorke, *Chaos: An Introduction to Dynamical Systems* (Springer, 1996; a second printing is dated 1997): **[V]** (citation); that the name comes from it is recalled. **[R]** The parameter set is credited by secondary sources to H. E. Nusse & J. A. Yorke, *Dynamics: Numerical Explorations* (Springer, 1994): **[V]** (citation); the credit itself was not confirmed. **[R]**
- **Check:** the attractor has a very small basin: from the standard start the orbit stayed bounded for `a ≤ 0.9` and escaped for `a ≥ 0.91`, and for `b ≤ −0.61`. The Lyapunov estimate was positive across `a = 0.75–0.9` (0.14–0.21). **[N]** The dials therefore stop at *a* = 0.9 and *b* = −0.6013. All four corners of the (*a*, *b*) dial rectangle stayed bounded in a test. **[N]**

#### ⚙ Mackey–Glass (time delay) — dials: delay *τ*, orbit length — 3-D view
- **Formula:** `x'(t) = β·x(t−τ)/(1 + x(t−τ)ⁿ) − γ·x(t)`, `β = 0.2`, `γ = 0.1`, `n = 10`, `τ = 17` (dial 6–30). Plotted: `x(t)` against `x(t−τ)`; Core 4 adds `x(t−2τ)`. RK4 with a step of about 0.1 that divides τ exactly, half-step history values from cubic interpolation; at least 3,000 time units are discarded, and the 1,500 points then span about 900.
- **Origin:** M. C. Mackey & L. Glass, "Oscillation and chaos in physiological control systems", *Science* 197 (1977) 287–289 **[V]** (citation), a model of blood-cell production that reacts late to its own level. The parameter set, a largest Lyapunov exponent of about 0.006 at τ = 17 <https://arxiv.org/abs/2609.02733> and chaos for `τ > 16.8` <https://arxiv.org/abs/2512.20906> are the usual values. **[V]** Chaos here is a numerical result; no proof is known. **[V]** <https://arxiv.org/abs/2001.09010>
- **Check:** steady at τ = 4 and 4.6, oscillating at 4.8 and above (linear theory puts the change at τ = 4.71). One peak height per cycle at τ = 6, 10 and 13, two at 14, seven at 16, and more than 70 different ones at 17 and above. Largest Lyapunov exponent: 0.000 at τ = 10, 14 and 16; **0.0054 at 17**; 0.0080 at 20; 0.0073 at 30. Halving the step from 0.1 to 0.05 changed `x(200)` by 2×10⁻⁵. **[N]**

---

## Core 2 — the Formula Blender

Crossfades two models into one picture. Pick **Formula A** (left base) and **Formula B** (right target) from the dropdowns; the plot shows A's points on the left, B's on the right, and a blended band between them. Every point is a weighted average of the matching A and B points, so the picture is a literal interpolation, not a statistical mixture.

- **Handover point** (formerly "Fade bar"): where the middle of the transition sits along the 1,500 points. Fully left is all B, fully right is all A. The readout shows the split, for example "A 50% · B 50%".
- **Blend smoothness** (0–100): width of the transition band. 0 is a hard cut; higher values use a smoothstep over a wider band.
- **Color A / Color B:** one color per formula. Both start as the same yellow, so the default looks like a single color. If they differ, each point's color is the same A→B blend as its position. For line plots the color changes segment by segment.
- **Re-roll A & B** draws fresh samples for both selected models. **Surprise me: random pair** (formerly "Surprise Me! [ RNG Overload ]") also picks two new models, a new fade position and smoothness, and random colors for A and B.
- **Seeds:** each slot keeps its own seed and attractor start, so slot A and slot B differ even when they hold the same model, and moving a model dial morphs the picture instead of re-drawing it.
- **Line vs. dots:** the result is drawn as a connected line only when both models are line models; otherwise as dots.
- **Normalization:** each sequence is normalized to a common range before blending. The Core 1 "Normal margins" switch also applies here.

---

## Core 3 — the Algorithmic Forge

A deliberately breakable random-number generator, drawn as a scatter of consecutive pairs. It shows why small or weak generators produce visible geometric patterns.

- **Generator:** an LCG, `X' = (a·X + c) mod 2ᵇ`, with the Numerical Recipes constants (`a = 1664525`, `c = 1013904223`) and a fixed seed (8675309), so the picture is reproducible between slider moves. Each plotted point `(x, y)` uses two successive states, each divided by `2ᵇ`. It draws 2,250 points (1.5 × 1,500) to fill the plane.
- **Memory (state size), 5–32 bits:** the value of *b*. Fewer bits means the sequence repeats sooner, so points land on a few lattice positions and clump. A warning is logged to the terminal at 8 bits or fewer. At 32 bits the state space is about 4.29 billion values.
- **Scrambling passes** (formerly "Statistical Randomness"), 0–10: how many xorshift passes (`X ^= X<<13; X ^= X>>>17; X ^= X<<5`, the Marsaglia triplet) are applied to each output before plotting. 0 shows the raw LCG's straight-line lattice; more passes spread the points out.
- **Extra compute** (formerly "Compute Weight"), 1×–1000×: simulates a heavier algorithm.
  - **Timing part:** every point runs `weight × 20` throwaway `Math.sqrt()` calls whose result is discarded. This changes only the **Draw time** readout (it turns red above 50 ms). The 20 per notch was cut from an earlier 200, which froze the page for seconds at the top of the slider.
  - **Real part:** every full 100 notches adds one extra hash round to each output (`v = imul(v, 0x45d9f3b) & mask; v ^= v >>> ⌊b/2⌋`). So 1–99× changes only the timer, 101× adds one round, and 1000× adds ten. The constant is a widely used integer-hash multiplier; it has not been tested here for quality.
- **Readouts:** **Draw time** is the time to generate the points in milliseconds. **Busywork** shows the throwaway sqrt loops per point and the extra scramble (hash) rounds currently applied.
- **Status:** this section was written from the code in `index.html`. Nothing here is tagged **[N]**: no numeric test of the generator quality was run.

---

## Core 4 — the 3-D viewer

A fourth panel that draws the real 3-D orbit of a model and lets you turn it. It lists every model that has a 3-D form: Lorenz, Rössler, Thomas, Chen, Aizawa, Chua, Halvorsen, Lü, Burke–Shaw, Rabinovich–Fabrikant, Dadras, Rikitake and the two Sprott jerk flows (flows) and RANDU (its raw triples, so the 15 planes can be found by rotating).

- **How it draws:** there is no 3-D library. Each point is rotated about the vertical axis by *azimuth*, tilted by *elevation*, optionally shrunk with distance (*perspective*), and drawn on an ordinary 2-D canvas. The orbit is first centered on its bounding box and scaled to unit radius so every model fills the view the same way. Near parts are drawn brighter and thicker than far parts (six depth layers). A small x/y/z key in the corner shows the orientation.
- **Controls:** *Auto-rotate* switch (Lucide `toggle-left` / `toggle-right`), *rotation speed* (0–90°/s), *azimuth*, *elevation*, *zoom*, *perspective* and *line / point size*, all generated from the `VIEW3D_PARAMS` list. The model's own dials (attraction, orbit length and so on) are mirrored below the view and stay in step with the same dials in Core 1.
- **Dragging:** drag the picture to turn it. With a mouse or pen, sideways changes azimuth and up/down changes elevation. On a touch screen only sideways drags turn the model, because an up/down swipe has to keep scrolling the page; two fingers pinch to zoom. Ctrl + scroll (also what a trackpad pinch sends) zooms; a plain scroll is left to the page. Auto-rotate waits while a drag is in progress. Every drag moves the matching slider, so the readouts stay in step.
- **Animation:** it runs only while Auto-rotate is on with a speed above zero, the plot is on screen and the tab is visible; otherwise it redraws only when a control changes. With the system "reduce motion" setting on, it starts with Auto-rotate off.
- **Why it matters:** a 2-D projection can hide structure. RANDU's planes only show from a particular angle; the Lorenz and Rössler folds are flattened in any single projection.
- **Check:** all 15 models in the viewer (14 flows plus RANDU) were checked for 1,500 finite 3-D points (the first 8 originally, the rest as they were added), normalized to a maximum radius of exactly 1; auto-rotation advanced 18° in 1.5 s at 12°/s and 60° in 1 s at 60°/s; it paused when the plot was off screen or Auto-rotate was off. **[N]**

---

## Core 5 — the Convergence Race

Estimates π by throwing *N* points ("darts") at the unit square: the share landing inside the quarter circle, times 4. Three point sets race: pseudo-random, Halton and Sobol (the `RACE_METHODS` registry; adding one is one line).

- **Boards:** one square per method showing the first *N* darts of one run, with the quarter-circle line. Hits are solid, misses faint.
- **Chart:** root-mean-square error of the π estimate over 32 runs against *N*, 8 to 16,384, on log-log axes. A grey dashed line shows the textbook error for independent uniform darts, `4·√(p(1−p)/N)` with `p = π/4`, which is `1.642/√N` (binomial standard deviation times 4).
- **Runs:** the pseudo-random method uses the seeded mulberry32 stream (`makeRng`), not `Math.random`, so a share link reproduces it. Halton and Sobol are fixed sequences, so each run adds a random offset modulo 1 to every point (a Cranley–Patterson shift: R. Cranley & T. N. L. Patterson, *SIAM J. Numer. Anal.* 13(6) (1976) 904–914 **[V]** (citation)). The shift keeps the even spacing and makes an average over runs meaningful.
- **Table:** the same numbers as text: this run's estimate and miss, and the typical (RMS) error. The sentence under it is computed live from those numbers.
- **Controls:** a "Darts thrown" slider (powers of 2 in quarter steps), *Run the race* (sweeps the slider over 7 s; jumps to the end under "reduce motion"), *Re-roll darts*, and dragging across the chart.
- **Sobol depth:** `SOBOL_BITS` was raised from 12 to 14 so the sequence reaches 16,384 points. The first five points are unchanged (`(0,0) (0.5,0.5) (0.75,0.25) (0.25,0.75) (0.375,0.375)`). **[N]**
- **Check:** averaged over 40 seeds (1,280 runs), the pseudo-random RMS error stayed within 0.977× to 1.026× of `1.642/√N` at all 45 slider stops (0.102 against 0.103 at N = 256; 0.0128 against 0.0128 at N = 16,384). **[N]** In the same test Halton and Sobol gave 0.030 and 0.029 at N = 256, and 0.0014 and 0.0012 at N = 16,384. **[N]**
- **Limits:** these figures are for this one test (a quarter circle in 2-D). The size of the advantage depends on the problem and its dimension, and no convergence rate is claimed for Halton or Sobol here. One run can beat or miss the typical figure by luck.
- **Colors:** cyan `#00ffff`, yellow `#fcee0a`, pink `#ff5cf0` and the grey guide `#b9b9c9`, checked against the plot background with the dataviz palette validator, all pairs: worst pair ΔE 9.7 under simulated color-blindness (grey against pink; 16.9 among the three methods) and 19.4 for normal vision, all at least 3:1 contrast. Each line also has its own dash pattern, and on wide screens a label at its end.

---

## Guided tour

*Take the tour* at the top of the page walks through 11 stops in about 2½ minutes: seven in Core 1 and one in each of Cores 2 to 5. It scrolls to a panel, moves that panel's real controls and explains the picture in a caption bar at the bottom of the screen.

- **Stops** are the `TOUR` registry: panel, length, title, text, and a `play(f)` function that sets the picture for any moment `f` from 0 to 1. To add one, add one entry; the count and the total time update themselves.
- **Controls:** Back, Pause / Play, Next and ✕ (or Esc). Scrolling, tapping or typing on the page pauses the tour, so a visitor can try the controls; Play then shows that stop again.
- **Your setup is saved first.** The last stop, ✕ and Esc all offer *Keep what's on screen* or *Put my setup back* (ticked models, dials, colors, layout, seeds, all Core 2 to 5 controls, folded panels and scroll position).
- **Financial models are not in the tour** and must not be added: it never opens the disclaimer dialog, never unlocks them, and unticks them while it runs if the visitor had already added them.
- **Same pictures for everyone:** Core 1 and Core 5 use a fixed seed (`TOUR_SEED`), except `Math.random`, which cannot be seeded, and Core 2 and Core 4, which use the page's current random start.
- **Reduce motion:** with that system setting on, nothing moves by itself. Each stop shows its finished picture and waits for Next.

---

## Share links

Every plot has a share button (Lucide `origami`). It copies a link that reopens the page with the current setup; the state is carried after the `#` in the URL and nothing is stored on a server.

- **Carried:** ticked models, Advanced switches, layout, changed colors and dials, Normal margins, High density, Middle-Square mode, every Core 2 to 5 control, the 3-D view, the random seeds, and which panel the link was shared from (the page opens scrolled to it).
- **Financial models are never written to or read from a link.** They stay behind the disclaimer dialog, so a link cannot bypass it or pass a financial plot around without it. If any are in use, the confirmation says they were left out.
- **Reproducibility:** seeds reproduce the seeded models exactly (the attractor start point is now derived from the seed). Generators that keep running state or use the browser's own `Math.random` (Math.random, LCG, xorshift, Middle-Square, logistic) redraw fresh dots.
- **Validation:** unknown ids are skipped, sliders clamp to their own range, colors must be six hex digits.
- **Check:** a setup touching every panel was written to a link and reloaded in a new tab; all compared values matched, including the first seeded points and the Core 5 RMS values. A hand-made link naming financial models loaded none of them. **[N]**

---

## Copulas

Copula models are plotted on uniform margins, except the Gaussian (standard-normal margins) and Student-t (t₄ margins) copulas. Sklar's theorem (A. Sklar, "Fonctions de répartition à *n* dimensions et leurs marges", *Publ. Inst. Statist. Univ. Paris* 8 (1959) 229–231) **[V]** is the reason a joint distribution can be split into margins plus a copula.

### Core models

#### Gaussian Copula (ρ = 0.8)
- **Formula:** `(z₁, ρ·z₁ + √(1−ρ²)·z₂)` from two standard normals; no tail dependence for |ρ| < 1.
- **Origin / finance link:** D. X. Li, "On default correlation: a copula function approach", *J. Fixed Income* 9(4) (2000) 43–54 **[V]** (citation); critique: F. Salmon, "Recipe for disaster: the formula that killed Wall Street", *Wired* (February 2009) **[V]** (article not opened; title and date confirmed).

#### Student-t Copula (ν = 4)
- **Formula:** correlated normals divided by `√(χ²_ν/ν)`. Lower/upper tail dependence `λ = 2·t_{ν+1}(−√((ν+1)(1−ρ)/(1+ρ)))`.
- **Origin:** S. Demarta & A. J. McNeil, "The t copula and related copulas", *Int. Statistical Review* 73(1) (2005) 111–129. **[V]** (citation)
- **Check:** at ρ = 0.8, `λ` = 0.604 (ν = 2), **0.490 (ν = 4)**, 0.293 (ν = 10), 0.073 (ν = 30), 0.001 (ν = 100), versus 0 for the Gaussian. **[N]** (computed numerically in the research pass).
- **Normal-margins view:** uses the exact closed-form t₄ CDF `F(t) = ½ + ¾x − ¼x³`, `x = t/√(4+t²)`, then probit. The CDF matches the textbook 97.5 % critical value 2.776 and a 200,000-draw simulation. **[N]**

#### Clayton Copula (θ = 2)
- **Formula:** `C(u,v) = (u^{−θ} + v^{−θ} − 1)^{−1/θ}`; lower-tail dependence `2^{−1/θ}` (0.707 at θ = 2); Kendall `τ = θ/(θ+2)` (0.5).
- **Origin:** D. G. Clayton, *Biometrika* 65(1) (1978) 141–151. **[V]** (citation) Sampling: Marshall & Olkin, *JASA* 83 (1988) 834–841 (Gamma frailty). **[V]** (citation)
- **Check:** joint lower tail (both < 0.1) 7.14 % against 7.09 % theoretical. **[N]**

### Advanced models ⚙

Sampling for the Archimedean families uses one template (Marshall & Olkin 1988 **[V]** (citation)): draw a latent `V` and two Exp(1) variates `E₁, E₂`, then `Uᵢ = ψ(Eᵢ/V)`. Tail-dependence and τ formulas follow the survey table at <https://arxiv.org/pdf/2310.17307> **[V]** and the R `VineCopula` documentation **[V]**.

#### ⚙ Gumbel Copula (upper tail) — dial: Kendall's τ
- **Formula:** `C(u,v) = exp(−[(−ln u)^θ + (−ln v)^θ]^{1/θ})`, `θ ≥ 1`, `τ = 1 − 1/θ`, upper-tail dependence `2 − 2^{1/θ}`.
- **Origin:** E. J. Gumbel, "Bivariate exponential distributions", *JASA* 55(292) (1960) 698–707. **[V]** (citation)
- **Sampling:** `V` is positive stable with index `1/θ`, generated by the Chambers–Mallows–Stuck method (J. M. Chambers, C. L. Mallows & B. W. Stuck, *JASA* 71(354) (1976) 340–344). **[V]** (citation) `ψ(t) = exp(−t^{1/θ})`.
- **Check:** simulated τ = 0.487 at θ = 2 (theory 0.5) and 0.753 at θ = 4 (theory 0.75); the stable sampler satisfies `E[exp(−S)] = e⁻¹` (0.3673 vs 0.3679). **[N]**

#### ⚙ Frank Copula (no tail dependence) — dial: θ
- **Formula:** `C(u,v) = −(1/θ)·ln(1 + (e^{−θu}−1)(e^{−θv}−1)/(e^{−θ}−1))`, `θ > 0`; `τ = 1 − (4/θ)(1 − D₁(θ))` where `D₁` is the Debye function. No tail dependence.
- **Origin:** M. J. Frank, *Aequationes Mathematicae* 19 (1979) 194–226. **[V]** (citation)
- **Sampling:** `V` is logarithmic-series with parameter `1 − e^{−θ}` (Kemp, *Applied Statistics* 30(3) (1981) 249–253; Devroye, *Non-Uniform Random Variate Generation*, 1986) **[V]** (citation); `ψ(t) = −ln(1 − (1−e^{−θ})e^{−t})/θ`.
- **Check:** simulated τ = 0.448 vs 0.457 formula at θ = 5, and 0.109 vs 0.110 at θ = 1; logarithmic-series mean 1.933 vs 1.938. **[N]**

#### ⚙ Joe Copula (sharp upper tail) — dial: θ
- **Formula:** `C(u,v) = 1 − [(1−u)^θ + (1−v)^θ − (1−u)^θ(1−v)^θ]^{1/θ}`, `θ ≥ 1`; upper-tail dependence `2 − 2^{1/θ}`; `τ = 1 − 4·Σ_{k≥1} 1/(k(θk+2)(θ(k−1)+2))`.
- **Origin:** H. Joe, *J. Multivariate Analysis* 46(2) (1993) 262–282. **[V]** (citation) Sibuya distribution: M. Sibuya, *Ann. Inst. Statist. Math.* 31 (1979) 373–390. **[V]** (citation)
- **Sampling:** `V ~ Sibuya(1/θ)`, `ψ(t) = 1 − (1 − e^{−t})^{1/θ}`. The Sibuya tail is heavy; the code searches exactly to 200 and uses the power-law tail beyond (a small approximation in the far tail).
- **Check:** simulated τ = 0.519 vs 0.518 from the series at θ = 3. **[N]** The series was also compared with the closed form `τ = 1 + 2/(2−θ)·[ψ(2) − ψ(2/θ+1)]` (ψ the digamma function, attributed to Joe 2014): 0.517963 vs 0.517963 at θ = 3, agreeing to 2×10⁻⁷. **[N]**

#### ⚙ Survival Clayton (upper tail) — dial: Kendall's τ
- **Formula:** Clayton rotated 180°: `(1−U, 1−V)`, `θ = 2τ/(1−τ)`. Upper-tail dependence `2^{−1/θ}`.
- **Origin:** standard rotation; see R. B. Nelsen, *An Introduction to Copulas*, 2nd ed. (Springer, 2006). **[V]** (citation)

#### ⚙ Marshall–Olkin (common-shock ridge) — dial: common-shock share α
- **Formula:** independent shocks `Z₁, Z₂ ~ Exp(1−α)` and a common shock `Z₁₂ ~ Exp(α)`; `X = min(Z₁, Z₁₂)`, `Y = min(Z₂, Z₁₂)`; plot `(e^{−X}, e^{−Y})`. Margins are uniform. Singular component on the diagonal with mass `α/(2−α)`; upper-tail dependence `α`. Both follow from the construction (`P(Z₁₂ < min(Z₁, Z₂)) = α/(α + 2(1−α))`); no source stating them for this parametrisation was found. **[R]**
- **Origin:** A. W. Marshall & I. Olkin, "A multivariate exponential distribution", *JASA* 62(317) (1967) 30–44. **[V]** (citation)
- **Check:** diagonal mass 0.424 vs 0.429 at α = 0.6, and 0.3335 vs 0.3333 at α = 0.5. **[N]**

#### ⚙ Clayton + Gumbel Mixture (both tails) — dial: Gumbel weight
- **Formula:** with probability *w* draw from Gumbel (θ = 2), else Clayton (θ = 2); both have τ = 0.5.
- **Origin:** finite mixtures of copulas are standard (see Nelsen 2006; Joe, *Dependence Modeling with Copulas*, CRC 2014 **[V]** (citation)); this particular pair is a teaching choice.

---

## Financial stochastic processes

Time-step models use 252 steps per year unless noted. Simulated paths illustrate model behavior; they are not forecasts.

**Hidden by default.** The whole financial group (its Core 1 rows, its Advanced-menu switches and its Core 2 choices) is hidden until you press *Add financial stochastic models…* at the bottom of the page (above the legal disclaimer) and accept a six-point disclaimer: education only; no advice; no firm affiliation; hypothetical, simulated results; no reliance for trading, allocation or private-debt analysis; "as is". The OK button stays disabled until the *I agree* box is ticked. Acceptance lasts for the browser tab's session (`sessionStorage`, key `pmrFinanceAccepted`); *Hide financial stochastic models* removes the models again and a new accept is required. Core 2 defaults to Logistic (A) and Lorenz (B) so it works while the group is hidden. The six points live in `FIN_TERMS` in `index.html`. A one-line notice (*Educational simulation only: hypothetical results, not investment advice*) sits between Core 1 and Core 2 and links to the full disclaimer in the footer.

### Core models

#### Geometric Brownian (GBM)
- **Formula:** `dS = μS dt + σS dW`; here `μ = 5 %`, `σ = 20 %`, exact log-step.
- **Origin:** P. A. Samuelson, "Rational theory of warrant pricing", *Industrial Management Review* 6(2) (1965) 13–39, where he proposes a "geometric" or "economic Brownian motion" because Bachelier's arithmetic version lets prices go negative **[V]** <https://link.springer.com/chapter/10.1007/978-3-319-22237-0_11> (reprint); the same issue holds his "Proof that properly anticipated prices fluctuate randomly", pp. 41–49. F. Black & M. Scholes, *J. Political Economy* 81(3) (1973) 637–654. **[V]** (citation)

#### Vasicek (Mean Reverting)
- **Formula:** `dr = κ(θ − r)dt + σ dW`; `κ = 0.1`, `θ = 5 %`, `σ = 2 %`.
- **Origin:** O. Vasicek, *J. Financial Economics* 5(2) (1977) 177–188. **[V]** (citation)

#### Jump-Diffusion Model
- **Formula:** Merton (1976) — GBM plus Poisson jumps, `λ = 8`/yr, jump ~ N(−15 %, 10 %), `σ = 15 %`.
- **Origin:** R. C. Merton, *J. Financial Economics* 3(1–2) (1976) 125–144. **[V]** (citation)

#### Heston Stochastic Volatility
- **Formula:** `dS = μS dt + √v S dW₁`, `dv = κ(θ − v)dt + ξ√v dW₂`, `corr = ρ`. `κ = 3`, `θ = 0.04`, `ξ = 0.6`, `ρ = −0.7`, `v₀ = 0.04`, `μ = 5 %`; Euler with full truncation.
- **Origin:** S. L. Heston, *Rev. Financial Studies* 6(2) (1993) 327–343 **[V]** (citation); full truncation: R. Lord, R. Koekkoek & D. van Dijk, *Quantitative Finance* 10(2) (2010) 177–194. **[V]** (citation)
- **Note:** these defaults violate the Feller condition (`2κθ = 0.24 < ξ² = 0.36`), so the variance can touch zero; full truncation is what keeps the simulation valid. **[N]** (arithmetic).

### Advanced models ⚙

#### ⚙ GJR-GARCH Returns (vol clustering) — dial: persistence
- **Formula:** `σ²ₜ₊₁ = ω + (α + γ·1{εₜ<0})·εₜ² + β·σ²ₜ`; `α = 0.04`, `γ = 0.08`; persistence `p = α + β + γ/2` (dial 0.85–0.995); `ω = σ²∞(1 − p)` with long-run daily volatility 1 %. Plots daily returns in %.
- **Origin:** R. F. Engle, *Econometrica* 50(4) (1982) 987–1007 (ARCH); T. Bollerslev, *J. Econometrics* 31(3) (1986) 307–327 (GARCH); L. R. Glosten, R. Jagannathan & D. E. Runkle, *J. Finance* 48(5) (1993) 1779–1801 (leverage term). **[V]** (citation)
- **Check:** return standard deviation 0.996 % (target 1.00 %) and excess kurtosis (3.85 > 3) over 60 paths. **[N]**

#### ⚙ Hawkes Process (self-exciting intensity) — dial: branching ratio *n*
- **Formula:** `λ(t) = μ + Σ α·e^{−β(t−tᵢ)}`; `μ = 1`, `β = 1`, `α = n·β`; the plotted line is `λ(t)`. Mean rate `μ/(1−n)`. Simulated by Ogata thinning.
- **Origin:** A. G. Hawkes, *Biometrika* 58(1) (1971) 83–90; Y. Ogata, *IEEE Trans. Information Theory* 27(1) (1981) 23–31 (thinning). **[V]** (citation) Finance survey: E. Bacry, I. Mastromatteo & J.-F. Muzy, "Hawkes processes in finance", *Market Microstructure and Liquidity* 1(1) (2015) article 1550005; arXiv:1502.04592. **[V]**
- **Check:** mean intensity 3.31 vs 3.33 theoretical at *n* = 0.7 over 40 paths. **[N]**

#### ⚙ Regime Switching (calm / stress) — dial: stress persistence
- **Formula:** two-state Markov chain; calm `μ = 10 %`, `σ = 12 %`; stress `μ = −20 %`, `σ = 35 %`; `P(stay calm) = 0.99`; `P(stay stress)` is the dial (default 0.95). GBM step within each state.
- **Origin:** J. D. Hamilton, *Econometrica* 57(2) (1989) 357–384. **[V]** (citation) (Hamilton's model is for growth-rate series; this is the standard price-process adaptation.)
- **Check:** average step variance 1.27e-4 vs 1.29e-4 expected from the stationary regime mix. **[N]**
- **Parameters are illustrative, not estimated.**

#### ⚙ Fat-Tailed Returns (Student-t) — dial: tail index ν
- **Formula:** i.i.d. log-returns `0.01·√((ν−2)/ν)·t_ν`, so daily volatility is fixed at 1 % and only the tails change. ν dial is geometric, 30 → 2.5.
- **Origin:** R. Praetz, *J. Business* 45(1) (1972) 49–55 (Student-t returns); B. Mandelbrot, *J. Business* 36(4) (1963) 394–419 (heavy tails); R. Cont, "Empirical properties of asset returns: stylized facts and statistical issues", *Quantitative Finance* 1(2) (2001) 223–236. **[V]** (citation)
- **Check:** realized daily volatility 0.994 % vs 1 % at ν = 4. **[N]**

#### ⚙ Variance Gamma (pure-jump Lévy) — dial: time-change variance ν
- **Formula:** log-price `X_t = θ·G_t + σ·W(G_t)` with gamma time change `G` (mean 1, variance ν per unit time); `θ = −0.1`, `σ = 0.2`, `r = 5 %`; martingale correction `ω = ln(1 − θν − σ²ν/2)/ν`.
- **Origin:** D. B. Madan & E. Seneta, *J. Business* 63(4) (1990) 511–524; D. B. Madan, P. P. Carr & E. C. Chang, *European Finance Review* 2(1) (1998) 79–105 (the journal was later renamed *Review of Finance*). **[V]**
- **Check:** variance of log increments 1.635e-4 vs 1.667e-4 expected `(σ² + θ²ν)·dt`. **[N]**

#### ⚙ Kou Jump-Diffusion (asymmetric jumps) — dial: jump intensity λ
- **Formula:** GBM plus Poisson jumps with double-exponential size: up with probability `p = 0.4`, mean `1/η₁ = 10 %`; down with probability `0.6`, mean `1/η₂ = 20 %`; `σ = 16 %`, `μ = 10 %`. Compensator `κ = p·η₁/(η₁−1) + (1−p)·η₂/(η₂+1) − 1`.
- **Origin:** S. G. Kou, "A jump-diffusion model for option pricing", *Management Science* 48(8) (2002) 1086–1101. **[V]** (citation) A secondary source (arXiv:1610.03086, §5.4) attributes `σ = 0.16`, `p = 0.4`, `η₁ = 10`, `η₂ = 5` to Kou's own example **[V]**; `μ = 10 %` and the rest were not confirmed. **[R]**
- **Check:** the compensator by simulation, −0.0554, vs −0.0556 from the formula. **[N]**

#### ⚙ CIR Short Rate (stays positive) — dial: volatility σ
- **Formula:** `dr = κ(θ − r)dt + σ√r dW`; `κ = 0.5`, `θ = 4 %`, 5-year horizon; Euler with full truncation. Feller condition `2κθ ≥ σ²` (σ ≤ 0.2).
- **Origin:** J. C. Cox, J. E. Ingersoll & S. A. Ross, *Econometrica* 53(2) (1985) 385–407. **[V]** (citation)
- **Check:** mean simulated rate 4.28 % vs 4 % long-run (Euler discretisation and finite horizon). **[N]**

---

## Related resources

- **strange-attractors.jujiplay.com** — an independent, third-party interactive viewer that animates strange attractors in 3-D (according to its page: Lorenz, Rössler, Thomas, Aizawa, Chen, Rikitake and others) and lets you adjust each system's parameters (for example the five parameters of the Dadras attractor, a three-scroll system; Dadras and Rikitake are both included here now). It is a good place to explore attractors beyond the ones here. The page names no author and states no license; this project is not affiliated with it, and nothing was copied from it. Its parameter sets were not used to choose ours (each was checked numerically here instead).

---

## Shared numerical methods

| Method | Used for | Reference |
|---|---|---|
| Box–Muller transform | normal draws | G. E. P. Box & M. E. Muller, *Ann. Math. Statistics* 29(2) (1958) 610–611 **[V]** (citation) |
| Marsaglia–Tsang gamma sampler | Clayton, Student-t, Variance Gamma | G. Marsaglia & W. W. Tsang, *ACM TOMS* 26(3) (2000) 363–372 **[V]** (citation) |
| Acklam probit (inverse normal CDF) | Normal-margins view | P. J. Acklam, "An algorithm for computing the inverse normal cumulative distribution function" (2003). Stated relative error below 1.15×10⁻⁹ **[V]** <https://stackedboxes.org/2017/05/01/acklams-normal-quantile-function/> (secondary; his own page is no longer online). Matches reference quantiles to 5×10⁻⁹. **[N]** |
| Chambers–Mallows–Stuck stable variates | Gumbel copula | see Gumbel above |
| RK4 integration | all continuous flows (Lorenz through the Sprott jerk flows), the double pendulum and Mackey–Glass | standard fourth-order Runge–Kutta (textbook) **[R]** |
| mulberry32 | seeded stream for advanced models | T. Ettinger, 2017, public domain **[V]** <https://gist.github.com/tommyettinger/46a874533244883189143505d203312c> |
| Durbin–Levinson recursion ("Hosking's method") | Fractal Terrain Profile | T. Dieker, *Simulation of fractional Brownian motion* (thesis), section "The Hosking method", under exact methods **[V]** <https://www.columbia.edu/~ad3217/fbm/thesis.pdf> |
| Ogata thinning | Hawkes process | see Hawkes above |

## Verification log

Run during the build that added the Advanced models (headless browser plus a separate harness):

- Mersenne Twister and PCG32 reproduce their published reference outputs; Sobol matches the standard first points.
- Copula samplers reproduce their theoretical Kendall's τ (Gumbel, Clayton, Frank, Joe) and the Marshall–Olkin diagonal mass.
- The stochastic financial models reproduce their theoretical moments (Hawkes mean rate, GJR volatility, variance-gamma increment variance, Student-t volatility, Kou compensator, regime variance).
- Every dial's default position reproduces its stated classic value.
- All 48 Advanced models return 1,500 finite points (checked in batches as they were added, and every dial position for the later attractors).
- Sprott (two flows), Clifford, de Jong, Lozi, Gingerbreadman, Duffing and the double pendulum: every dial at 0 / 50 / 100 % over 25 random re-roll seeds was finite and bounded, and every default reproduced its classic value. The Lozi corners were tested separately.
- Dadras and Rikitake: all dial positions (0 / 50 / 100 %) over 40 random re-roll seeds were finite and bounded (largest coordinate seen 31.9 and 11.5), and every default reproduced its classic value.
- Lü, Burke–Shaw and Rabinovich–Fabrikant were run at every dial position (0 / 50 / 100 %) for 40 random re-roll seeds each: all finite, none ran away (largest coordinate seen 70.6 for Lü, 5.5 for Burke–Shaw, 2.4 for Rabinovich–Fabrikant), and every default reproduced its classic value.
- When the extra attractor dials and Core 4 were added, every dial of every model was run at 0 %, 50 % and 100 % in both its 2-D and 3-D form (all finite, 1,500 points), and every dial's default reproduced its classic value.

- Logistic bifurcation, Poisson-disk, Lévy flight, fractal terrain, Hopalong and Mackey–Glass (22 December 2026): checks listed in each entry; every dial at 0 / 50 / 100 % over 8 seeds gave 1,500 finite points, and every default reproduced its classic value. Their six colors were checked against each other: worst pair ΔE 18.0 normal, 9.4 simulated color-blind, contrast at least 5.7:1.
- High density (22 December 2026): the ordinary 1,500 points of Clifford, de Jong and Hopalong were compared with the previous version at 24 seed and dial combinations each and are identical; the first 1,500 of the 500,000 dots are those same points; every dot was finite and landed inside the picture at 120 random dial settings per map; a share link reproduced all 500,000. One map takes about 50 ms on the test machine and 0.2 s with the processor slowed four times to imitate a phone.
- Guided tour (22 December 2026): run start to finish in Chromium with no page errors. A default page, a shared-link page and a heavily customised page (own colors, dials, Overlay, High density, folded panels, financial models added) each came back identical afterwards, down to the pixels of the five plots compared (Cores 1, 2, 3 and 5). No financial model was shown or unlocked at any stop. Every plot fits above the caption bar at 390×844, 320×568, 768×1024 and 1440×900, and with a phone held sideways at 844×390, 667×375 and 568×320. **Not** tested in Safari, on a real iPhone or with a screen reader.
- **Citation check, 22 December 2026.** The first version of this line said every citation had been searched and about 100 items re-tagged **[V]**. **That was wrong:** the search had been done for most entries, but only 17 tags had been changed and the Shared numerical methods table had been skipped. It was then redone: the journal references tagged **[V] (citation)** were matched on title, year, volume and pages against publisher records (OpenAlex, Crossref, RePEc) and re-tagged one by one. That confirms that a paper exists as cited, not that this file describes it correctly. Corrections made: the Sprott quadratic flow is from his 1997 paper, not the 1994 one; the Sprott piecewise-linear flow's source was not found and the wrong citation was removed; Aizawa is Langford's system; the Clifford and de Jong book attributions were dropped; Dadras `c = 1.7` is no longer called "the published set"; Paskov & Traub pages, the Wichmann–Hill title, the Ikeda reference, Salmon, Sklar and the Samuelson GBM paper were completed. Still **[R]**: Chen's `c ∈ [20, 28.4]` range, the Ikeda *u* values, the Chua constants, the Dadras equations and parameters, the Duffing parameter set, the Rössler classic values, the Tinkerbell credits, Kou's `μ`, Roberts' page and the Burke–Shaw parameters. No earlier **[N]** result was re-run, except the Mersenne Twister outputs (reproduced from scratch).

**What this does *not* show:** that a cited paper says what this file says it does, that a published parameter set was recalled correctly, or that the models are suitable for any real-world purpose.

## Not yet included

Candidates from the research pass that are **not** implemented (3-D views for the 2-D maps and the copulas; High density for the other 2-D maps), usually because the equations or parameters were not verified against primary sources: rough volatility (rough Bergomi, rough Heston), multifractal random walk, SABR, Bates, local volatility, the Merton structural credit model, the Vasicek one-factor loan-loss model, Geltner / Getmansky–Lo–Makarov return smoothing, nested and vine copulas, Hüsler–Reiss and Galambos extreme-value copulas, Brock–Hommes heterogeneous-agent map, the 2-D sine-logistic and logistic-adjusted-sine maps, xoshiro, Philox, and Owen-scrambled Sobol.

## Adding a model

1. **Generator.** Write a function returning 1,500 `{x, y}` points. Anything random uses `makeRng(simSeed)`, never `Math.random`, so dial drags morph the picture and share links reproduce it (copy the pattern of a nearby model). Continuous flows use `integrateFlow` (RK4 with the runaway restart).
2. **Registry entry.** Add one entry to `MODELS` in `index.html`: `id`, `cat` (`seq`, `att`, `cop` or `fin`), `name`, a one-sentence plain-English `note`, `type` (scatter or line), `color`, `gen`. Add `adv: true` to put it in the Advanced menu. Optional: `dials` (each with `weak`, `strong`, `classic`, `fmt`, and `log` or `only2d` where needed, so the slider starts at the classic value); `gen3` plus `proj` to give it a 3-D form in Core 4; `orbit` for a 2-D map, which makes it eligible for High density (let `gen` use it through `orbitPoints()` so the equation is written once); `defA` / `defB` to make it a Core 2 default.
3. **Constants.** Add the published constants to the tuning-constants block, with a comment pointing to this file. Use literals inside `MODELS` for dial values (the registry is evaluated before the constants).
4. **Color.** Pick a color with at least 3:1 contrast against the plot background that is not close to an existing one. Overlay uses its own checked palette (`OVERLAY_COLORS`) for the first six layers, so a new model's color does not affect it. Every plot also carries a name label, and Overlay adds a marker shape, so color is never the only cue.
5. **Financial models.** A model with `cat: "fin"` is hidden behind the disclaimer gate automatically. After adding one, check that it stays out of Core 1, the Advanced menu, Core 2, Surprise me and share links until the disclaimer is accepted.
6. **Tests.** Check that the model returns 1,500 finite points at every dial position (0 / 50 / 100 %) over many re-roll seeds, that the default reproduces the classic value, that it does not run away, and that a share link round-trips. Run a numeric check against a published value or a theoretical identity before tagging anything **[N]**.
7. **This file.** Add an entry with the formula, parameters, origin and a confidence tag, and update the counts in the Verification log.

## Disclaimer

**LEGAL & EDUCATIONAL DISCLAIMER:** STOCHASTIC_OS V7 and all mathematical models, generators, and visualizers hosted on Post Millennium Renaissance are provided strictly for educational, experimental, and academic purposes. The outputs of these stochastic processes, copulas, and Monte Carlo simulations do not constitute financial, investment, legal, or tax advice. Furthermore, these tools are independent, personal software projects. They do not represent the views, strategies, risk management frameworks, or fiduciary recommendations of any registered investment adviser, alternative investment sponsor, or financial institution.

All financial and asset-pricing models are purely theoretical simulations relying on pseudorandom number generation. They are inherently incapable of predicting actual market performance, pricing, or real-world default correlations. Users must not base any personal or professional trading, capital allocation, or private debt analysis on the outputs of this software. This tool is provided "as is" without warranty of any kind regarding its computational accuracy or statistical validity.

*The same text appears at the bottom of the tool's page.*

**About the references in this document:** citations and formulas were compiled from memory and secondary sources and may contain errors; the confidence tags near the top show how far each has been checked. Verify against primary sources before relying on any of it.

## License

Code and documentation in this folder: © 2026 Post Millennium Renaissance. All rights reserved. Patent documents and third-party images are not covered. See [LICENSE](LICENSE); use beyond personal use of the tool needs written permission, asked through postmillenniumrenaissance.com. Before 2026-12-28 the folder was published under PolyForm Noncommercial 1.0.0. Earlier versions of this folder were published under the MIT License (code) and CC BY 4.0 (documentation); copies already obtained under those terms keep them. The site name and branding are not licensed for reuse, and third-party material (for example the linked strange-attractors.jujiplay.com) is not covered. The disclaimer above applies to all uses.
