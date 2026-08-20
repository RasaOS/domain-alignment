---
title: Visual Symbol Atlas — what each glyph does, seen
element: rasa.domain.alignment
layer: core/index
sources: []
---

# Visual Symbol Atlas

The **picture layer** of the notation — the visual sibling of
[SYMBOLS.md](SYMBOLS.md). Where the registry gives each glyph its
*meaning* and its *canonical home*, this file gives each glyph its
**picture**: the one image or motion the symbol encodes, so a formula
can be read as a shape before it is read as arithmetic.

**Rendered edition.** This file has a drawn companion —
[`docs/visual-symbol-atlas.html`](../docs/visual-symbol-atlas.html), a
self-contained page carrying the same content plus **seventeen plates**: the
two triangles, divergence against curl, Σ becoming ∫, the unit circle, e's
subtangent, the golden spiral, the commutator's unclosed square, the metric's
stretched grid, the selection sieve, 8-divides-360 against 7-does-not, the
linked rings, and time's spiral. Build notes in
[`docs/atlas/README.md`](../docs/atlas/README.md). Repo-side only — it does not
install into consumers.

**Two columns do the work.** *One word* is the glyph compressed to a
single gesture — ∇ is **slope**, e is **growth**, i is **rotation**,
π is **cycle**, ϕ is **proportion**. *The picture* is that gesture drawn
in a sentence.

**Scope note (hard boundary).** This file teaches notation; it makes no
theory claims. Parts I–III are **mainstream mathematics and physics,
read visually** — unmarked glyphs, mainstream senses, per the A-mark
contract ([SYMBOLS.md § The A-mark](SYMBOLS.md#the-a-mark--designating-alignment-symbols)).
Part IV gives the same treatment to the corpus's own **marked**
symbols, drawing its meanings from the registry rather than adding to
them. Alignment ↔ mainstream *correspondences* stay where they belong:
the translation table in [vocabulary.md](vocabulary.md).

---

## The two triangles (the shortest possible start)

Almost every reader's first symbol question is the triangle, and there
are two of them pointing opposite ways — which is the whole lesson:

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **Δ** | Delta (upright) | **change** | The gap between two places: end minus start. A finite step you can point at on a graph — *how much it changed*. |
| **∇** | Nabla / del (inverted) | **slope** | An arrow standing on the hillside pointing straight uphill, its length the steepness — *which way it changes fastest, and how hard*. Force is the downhill version, F = −∇V. |

Δ answers **how much**. ∇ answers **which way**. Everything in Part I is
one of a handful of gestures at that level.

---

## Part I — The gestures (what a symbol *does*)

Operators are verbs. There are only about six verbs in all of physics
notation; the rest is dialect.

### A. Slope — "which way does it lean"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **Δ** | Difference | change | End minus start. A step of finite size. |
| **δ** | Variation / sliver | nudge | A difference shrunk to a whisper — a nudge you take to see what happens, then give back. (As **δ(x)**, Dirac's spike: all height, no width, area exactly one.) |
| **d** | Differential | last sliver | The nudge after the shrinking finishes — the step so small it has become a direction. |
| **∂** | Partial derivative | one-way slope | A *d* with a bend in it, and the bend is the warning: freeze every other variable, tilt along this axis only. |
| **∇** | Gradient | slope | The uphill arrow — direction of fastest increase, length = steepness. |
| **∇·** | Divergence | spreading | How much is flowing *away* from a point. Positive = a spring, negative = a drain, zero = whatever comes in goes out. The dot collapses the arrow into a single number. |
| **∇×** | Curl | swirl | How much the flow spins around a point. The cross keeps an arrow, and it points along the *axis* of the spin — the direction your thumb goes when your fingers follow the whirl. |
| **∇²** | Laplacian | sticking out | A point compared to the average of its neighbours. Zero means perfectly blended in. Positive means you're sitting in a dip. This one operator drives diffusion, heat, and every wave. |
| **□** | d'Alembertian | spacetime slope | The Laplacian with time folded in (∂ₜ²/c² − ∇², sign by convention). A wave is exactly the thing that makes this box read zero. |
| **ẋ** | Newton's dot | per second | The rate of change in time — a dot above means "and how fast is that moving." |
| **f′** | Prime | per whatever | The same slope, taken against whatever the function's own variable is. |

### B. Accumulation — "add it all up"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **Σ** | Sum | staircase | A Greek S built from steps: add these terms, one rung at a time. |
| **Π** | Product | staircase, multiplied | The same ladder, but each rung multiplies instead of adds. |
| **∫** | Integral | smooth sum | An S stretched until the steps vanish — the area swept out under a curve as the variable slides. Total collected. |
| **∮** | Closed-loop integral | round trip | Leave, go all the way around, come back. Whatever *doesn't* cancel on return is the interesting thing: winding, circulation, flux, charge. |
| **∬ ∭ ∯** | Multiple integrals | over a sheet / a solid / a closed shell | The same accumulation across more dimensions at once. |
| **⟨·⟩** | Average | typical | Brackets that flatten fluctuation down to the one value that stands for the whole. |

### C. Turn — "go around"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **i** | Imaginary unit | quarter turn | Multiplying by i stretches nothing — it *rotates ninety degrees*. Do it twice and you're facing backwards: i² = −1. This is the entire reason i lives wherever waves live. |
| **e^{iθ}** | Euler's formula | the circle | Growth's number with rotation's number in its exponent, and the growth cancels into pure spin: the point sitting at angle θ on the unit circle. Rotation compiled into arithmetic. |
| **π** | Pi | half turn | One full lap is 2π; π is the half-lap that lands you on −1, facing the way you came. Circumference per diameter — the number of every cycle. |
| **τ = 2π** | Tau | whole turn | The full lap, for people who'd rather count laps than half-laps. |
| **θ** | Angle | where on the turn | How far around you've gone. |
| **ω** | Angular frequency | turn rate | Radians of the cycle per second — the speedometer of going round. Multiply by time to get the angle: θ = ωt. |
| **×** | Cross product | axis of turn | Two arrows produce a third one sticking out of their plane — a rotation you can point at. Its length is the area they span. |
| **∧** | Wedge | the sheet itself | The same object kept as an oriented *slab of area* instead of an arrow — the version that still works when there's no "out of the plane" to point to. |

### D. Growth — "more makes more"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **e** | Euler's number (2.71828…) | growth | The one base whose rate of growth *equals its current size*. Anything that grows or decays in proportion to how much of it there already is — interest, population, cooling, decay, charging — compiles to e. It is not a number about circles; it's the number of becoming. |
| **e^x** | Exponential | compounding | Interest paid infinitely often. The curve that never stops accelerating because its own height is its engine. |
| **ln** | Natural log | how long it took | The exponential read backwards: given the growth, recover the time. Turns multiplying into adding. |
| **ϕ** | Golden ratio (1.618…) | proportion | The one split where the whole is to the larger part as the larger is to the smaller. Grow a rectangle by ϕ and it is *the same rectangle* — growth that preserves shape. Limit of the Fibonacci ratios; the spiral that never changes as it opens. |
| **∝** | Proportional to | same shape | Everything about the relationship except its size. Strip the constant, keep the law. |
| **√** | Root | undo the square | The side length that would give this area. |

### E. Balance and approach — "how close are we"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **=** | Equals | the same | Two names for one thing. |
| **≡** | Identical / defined as | true always | Not a coincidence to be checked — a definition, or true at every point. |
| **≈** | Approximately | close enough | Equal for the purposes at hand. |
| **∼** | Goes like | same size | Same order of magnitude, same scaling behaviour, constants ignored. |
| **→** | Tends to | heads toward | Motion, not arrival. |
| **lim** | Limit | destination | Where the process is heading, whether or not it ever gets there. |
| **∞** | Infinity | no last one | Not a large number — the absence of a final one. |
| **±** | Plus-or-minus | both branches | Two answers where the mathematics won't choose. |
| **≪ ≫** | Much less / greater | droppable | So much smaller that it can be thrown away without lying. The workhorse of every approximation in physics. |
| **∴** | Therefore | and so | The step is finished. |

### F. Combining — "put two things together"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **·** | Dot product | overlap | How much of this points along that. Collapses two arrows to one number; zero means perpendicular — no shared direction at all. |
| **⊗** | Tensor product | both at once | Not "and" as a list — "and" as *every combination*. Dimensions multiply. Two two-state systems make four states, not four dimensions of list. |
| **⊕** | Direct sum | side by side | Two things kept separate in one container. Dimensions add. |
| **[A,B]** | Commutator | does order matter | AB − BA. Zero means the two leave each other alone; nonzero means measuring one disturbs the other. Physics' formal word for *interference*. |
| **{A,B}** | Anticommutator / Poisson bracket | does swapping flip it | AB + BA in quantum mechanics (the sign-flipping partner of the commutator); in classical mechanics the same braces mean the Poisson bracket — the commutator's ancestor. |
| **†** | Dagger | mirror | Flip and conjugate — the operator seen from the other side. A = A† ("self-adjoint") is how a symbol promises its measurements come out real. |
| **z\*, z̄** | Conjugate | reflection | Flip the imaginary part: reflect across the real axis. Rotation runs backwards. |
| **⟨ψ\|χ⟩** | Inner product (bracket) | how much of one is the other | The overlap of two states. Split the bracket and you get ⟨ψ\| and \|χ⟩ — a question and a thing being asked. |
| **\|ψ⟩** | Ket | the state | Everything knowable about the system, held as one object. |

### G. Size and bound — "how much is there"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **\|x\|** | Absolute value | size | How big, direction discarded. |
| **‖v‖** | Norm | length | The arrow's length, by Pythagoras in however many dimensions. |
| **\|ψ\|²** | Modulus squared | how much is here | The bridge from a complex wave to a real quantity you can meter: probability, intensity, energy density. Squaring throws the phase away and keeps the presence. |
| **‖·‖_F** | Frobenius norm | matrix size | Every entry squared, summed, rooted — a whole matrix's size as one number. |
| **sup, inf** | Supremum / infimum | ceiling, floor | The tightest bound above and below, whether or not it is ever reached. |

### H. Sets and logic — "who's in, what follows"

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **∈** | Element of | in the club | This one belongs to that collection. |
| **⊂ ∪ ∩** | Subset, union, intersection | inside / either / both | The three ways collections relate. |
| **∀ ∃** | For all / there exists | every / at least one | An upside-down A and a backwards E — "All" and "Exists", written as their own initials turned over. |
| **⇒ ⇔** | Implies / iff | then / exactly when | One-way and two-way logical arrows. |
| **∂Ω** | Boundary | the edge | The same ∂ glyph in geometric clothing: the rim of a region. (Stokes' theorem is the sentence "what happens on the edge is the sum of what happens inside.") |

---

## Part II — The quantities (what a symbol *is*)

Letters name things. Grouped by what they picture, not alphabetically.

### Motion and mechanics

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **x, r** | Position | where | The place, or the arrow from origin to it. |
| **v** | Velocity | how fast, which way | Position's slope in time. |
| **a** | Acceleration | change of motion | Velocity's slope — the thing you actually feel. |
| **m** | Mass | reluctance | How hard it is to change this thing's motion. Not "how much stuff" — *how stubborn*. |
| **p** | Momentum | how much motion to stop | Mass times velocity: the quantity a collision hands around and never destroys. |
| **F** | Force | push | What bends a trajectory. In a potential, the downhill arrow: F = −∇V. |
| **L** | Angular momentum | how hard to stop the spin | r × p — momentum with a lever arm; why a spinning top stays up. |
| **τ** | Torque | twist | r × F — force with a lever arm. |
| **I** | Moment of inertia | spread-out-ness | Mass counted by how far it sits from the axis — reluctance to being spun. |
| **W** | Work | force × distance | Energy handed over along the way. |

### Energy, heat and counting

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **E** | Energy | the budget | The convertible currency; conserved because the laws don't care what time it is. |
| **K, U/V** | Kinetic / potential | motion / position | Energy of moving, energy of *being somewhere* — the two pockets it moves between. |
| **T** | Temperature | jiggle | Not heat — how *hard* the average jiggle is, independent of how much stuff is jiggling. |
| **Q** | Heat | energy in transit | Energy crossing a boundary because of a temperature difference. |
| **S** | Entropy | how many ways | The count of microscopic arrangements that look identical from outside (S = k_B ln W). It grows because there are simply more ways to be disordered. |
| **H, G, F** | Enthalpy, Gibbs, Helmholtz | budgets with rent | Energy after subtracting what the environment claims — the parts actually available to do something. |
| **P** | Pressure | push per area | Collisions per wall, smoothed. |

### Waves and fields

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **λ** | Wavelength | ripple length | Crest to crest. |
| **f, ν** | Frequency | ripples per second | How often a crest goes past you. |
| **k** | Wavenumber | ripples per length | Frequency's spatial twin: k = 2π/λ. |
| **A** | Amplitude | how tall | The size of the swing. |
| **ψ, Ψ** | Wavefunction / field | the whole state | Everything present, held as a wave — phase and amplitude together. |
| **Φ** | Flux | how much threads through | Field lines crossing a surface, counted. |
| **E** | Electric field | push per charge | Where a unit charge would be shoved. |
| **B** | Magnetic field | twist per moving charge | The field that only pushes on things already moving, and always sideways. |
| **ρ** | Density | how much per volume | Stuff, charge, or mass, per unit of room. |
| **J** | Current density | flow per area | How much crosses a square metre each second, and in which direction. |
| **ε₀, μ₀** | Permittivity, permeability | how much empty space yields / wraps | The vacuum's two stiffnesses; their product fixes the speed of light. |
| **σ** | Conductivity / cross-section | how easily / how big a target | Two common senses: how readily current flows, and the effective area a particle presents to be hit. |

### Quantum

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **h** | Planck constant | action per cycle | The smallest meaningful amount of "energy × time" a whole cycle can carry. |
| **ℏ** | Reduced Planck constant | action per radian | h divided by a full turn — the natural unit once you measure the cycle in radians instead of laps. |
| **Ĥ** | Hamiltonian | the time-stepper | The machine that says how the state moves forward; its eigenvalues are the energies the system is allowed to have. |
| **\|ψ\|²** | Probability density | where it likely is | The wave's presence, made measurable. |
| **[x̂,p̂]** | Canonical commutator | why sharpness costs | = iℏ. Position and momentum disturb each other; the uncertainty principle is this one non-zero bracket, restated. |
| **s, ↑↓** | Spin | intrinsic turn | Angular momentum that isn't going anywhere — a turn the particle *is*, not one it does. |
| **α** | Fine-structure constant | how hard light grabs charge | ≈ 1/137, pure number, no units. The strength of electromagnetism itself. |

### Relativity and gravity

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **c** | Speed of light | the conversion rate | Less "how fast light goes" than the exchange rate between distance and duration — the reason space and time are one fabric. |
| **γ** | Lorentz factor | the stretch | 1/√(1−v²/c²) — how much moving clocks slow and moving rulers shorten. One at rest, unbounded at c. |
| **τ** | Proper time | your own clock | Duration as measured by the thing itself, not by anyone watching. |
| **g_μν** | Metric | the ruler at each point | How to measure distance *here* — and it differs from place to place. Gravity, entirely. |
| **R_μν, R** | Ricci tensor / scalar | how much the ruler bends | Curvature, compressed to what matters for gravity. |
| **G_μν** | Einstein tensor | the bending that answers to matter | The left side of Einstein's equation; the right side is stress-energy. |
| **T_μν** | Stress-energy | what does the bending | Energy, momentum and pressure in one bookkeeping object. |
| **Λ** | Cosmological constant | the push in empty space | A tension the vacuum carries whether or not anything is in it. |
| **G** | Newton's constant | how loudly mass speaks | The tiny number setting how much curvature a given mass buys. |

---

## Part III — Constants that are pictures

Some numbers are not measurements — they are shapes that happened to
come out as numbers.

| Symbol | Value | One word | The picture |
|---|---|---|---|
| **π** | 3.14159… | cycle | Going around. Half a lap; circumference per diameter. |
| **e** | 2.71828… | growth | Becoming. The base whose growth is its own size. |
| **i** | √−1 | rotation | Turning without stretching. A quarter turn, made arithmetic. |
| **ϕ** | 1.61803… | proportion | Growth that keeps its shape. |
| **√2** | 1.41421… | the diagonal | The square's corner-to-corner, in units of its side. |
| **√3** | 1.73205… | the triangle's height | The vesica / hexagon ratio — the height of an equilateral triangle of side 2. |
| **√5** | 2.23607… | the pentagon | The diagonal that builds ϕ: ϕ = (1+√5)/2. |
| **0** | — | the origin | The place you measure from, and the thing that makes a claim into an equation. |
| **1** | — | the unit | Whatever you decided to count in. |

**The four that make a sentence.** e^{iπ} + 1 = 0 reads visually as:
*take growth, turn it instead of growing it (i), go half a lap (π), and
you land one unit on the other side of the origin.* Not a curiosity — a
picture of how growth and rotation are the same operation seen from two
angles.

---

## Part IV — The corpus's own marks

The same treatment for Alignment Theory's **marked** symbols. Meanings
here are taken from [SYMBOLS.md](SYMBOLS.md) — this section adds the
picture and nothing else. Per the A-mark contract, every glyph below is
either marked (subscript/superscript A) or self-designating; unmarked
glyphs above keep their mainstream senses.

### The field and its phase

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **Ψ** | The field | what is present | Everything the substrate is currently doing, written as the sum of the harmonics its context permits. |
| **aₙ** | Mode amplitude | how much of this note | The loudness of one allowed harmonic in the chord. |
| **φ** | Phase | where in the cycle | Not "how much" but "how far around" — the position of a point of the substrate within its own turn. The corpus's fundamental coordinate. |
| **∇φ** | Phase gradient | the slope of the turn | Which way the cycle falls, and how steeply — the mainstream ∇ picture applied to phase. |
| **c_φ** | Phase speed | how fast the turn travels | The rate at which phase itself propagates through the substrate. |

### The selection rule

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **P_D** | The projector | the sieve | A filter with holes cut only where the allowed harmonics are: everything permitted passes through unchanged, everything else is zeroed. |
| **χ₃₆₀(k)** | The mask | yes/no per note | The sieve written as a list of ones and zeros, one entry per mode number. |
| **D₃₆₀** | The divisor set | the founding menu | The 24 numbers that divide 360 — the harmonics that close on a 360-cycle without leftovers. |
| **D_{N(t)}** | The contextual set | this context's menu | The same idea with the cycle no longer fixed: whichever harmonics *this* system's cycle admits, right now. |
| **N(t)** | The context cycle | the current lap length | How long one turn of the present context is — and it moves. |
| **σ(H)** | The spectrum | the context's own notes | An operator's eigenvalues: the allowed set read directly off the dynamics rather than assumed. |
| **[P, H] = 0** | Emergence criterion | the sieve holds still | A filter is a real selection rule only if the context's own motion leaves it unchanged — the commutator picture (§ F) doing the load-bearing work. |
| **gcd, lcm** | Cycle arithmetic | shared lap / smallest common lap | What two cycles agree on, and the shortest cycle that contains both — how contexts compose. |

### Coherence, drive and loss

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **α_A** | Coherence index | how in-tune | How much of the energy is sitting in allowed harmonics rather than scattered outside them. |
| **γ_A** | Loss rate | leak (amplitude) | How fast a mode's swing bleeds away. |
| **Γ_A** | Phase-leakage coefficient | leak (energy) | The same leak counted in energy rather than amplitude — twice γ_A in the linear regime. |
| **S_A** | Drive / source | the push from outside | What feeds a mode — including the act of measuring it. |
| **η_A** | Update rate | how fast it tracks | How quickly coherence chases its drive. |
| **κ_A** | Coupling | handover strength | How readily one harmonic passes energy to the next. |
| **λ_A** | Misfit penalty | the fine | How hard the action punishes field content lying off the allowed set; infinite penalty = a hard sieve. |
| **Λ_A** | Saturation ceiling | the cap | The Born–Infeld ceiling — field strength flattens instead of running away. |

### Energy, tensors and topology

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **E_A** | Resonant energy | coherence, weighed | Substrate density × phase-speed² × presence — the corpus's replacement reading for E = mc². |
| **ρ_A** | Substrate density | how much lattice | How much substrate there is locally to carry the resonance. |
| **R^(A)_μν** | Resonance tensor | the interference pattern | Every pair of harmonics beating against each other, indexed. Marked precisely because bare R_μν is Ricci curvature. |
| **T^(A)_μν** | Harmonic stress-energy | the pattern's weight | Mode intensities weighted into tensor form. |
| **h^(A)_μν(n)** | Mode weight | one note's share | How much a single harmonic contributes to each tensor slot. |
| **q** | Charge (winding) | how many twists | Phase counted all the way around a closed loop — and it can only come out whole. The ∮ picture with phase inside. |
| **Q_top** | Topological charge | the knot number | The count time cannot untie: nonzero only when defects are actually linked. |
| **Lk** | Linking number | how many times threaded | Two closed loops, counted by how often each passes through the other. |

### The operator system

| Symbol | Name | One word | The picture |
|---|---|---|---|
| **Ĝ, M̂, Â, L̂, D̂, B̂** | The six operators | the six dials | Geometry, Material, Alignment, Loss, Drive, Boundary — the knobs any system actually has. The hats free the bare letters for mainstream G, M, A, L, D, B. |
| **R** | The alignment map | best fit | The rotation that carries one system's operator as close as possible onto another's. |
| **𝓔** | Misalignment functional | the leftover gap | How far the best fit still misses. |
| **𝓕** | Reality functional | gap plus leak | Misalignment plus loss — what gets minimized. |
| **argmin** | The minimizer | the winner | Not the smallest value — the *configuration that achieves it*. |

---

## How to read an unfamiliar formula

The atlas collapses to a four-step habit:

1. **Find the verb.** Is the outermost symbol a slope (∇, ∂, d), an
   accumulation (∫, Σ, ∮), a turn (i, e^{iθ}, ×), or a comparison
   (=, ≈, ∝)? That is what the equation *does*.
2. **Read the balance.** What sits on each side of the =? An equation is
   always a claim that two descriptions of the same thing agree.
3. **Name the nouns.** Which quantities are being related — and in which
   register (Part II mainstream, Part IV marked)?
4. **Say it aloud without symbols.** If it can't be said, it isn't
   understood yet. [EQUATIONS.md](EQUATIONS.md) carries a *Reads as* for
   every equation in the corpus for exactly this reason.

---

See also: [SYMBOLS.md](SYMBOLS.md) (the symbol registry — meaning,
canonical home, status, collisions), [EQUATIONS.md](EQUATIONS.md) (the
equation registry — every equation's plain reading),
[vocabulary.md](vocabulary.md) (the lexicon + the Alignment ↔ mainstream
translation table).
