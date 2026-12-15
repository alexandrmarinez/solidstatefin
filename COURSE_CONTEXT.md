# Course context and study map

## Scope and answer format

The final covers the entire ES 3063 course. The earlier exams establish the style, while the uploaded lectures extend the scope through minority-carrier injection and the ideal diode equation. The later material belongs in final preparation even though it was not covered by the first three exams.

For a conceptual answer, give a verdict and a physical reason or governing equation. State assumptions whenever they affect whether a statement is true. For a calculation, identify the unknown, draw the relevant geometry or profile, choose the model, rearrange the equations, substitute with units, and check the sign or scale. A clear solvable setup matters even when arithmetic is unfinished.

## How the topics connect

| Topic | What to understand and calculate | Where to practice |
| --- | --- | --- |
| Crystals and modern physics | Lattice plus basis; SC/BCC/FCC/diamond atom counts; Miller indices; planar and linear density; photoelectric and Compton effects; de Broglie wavelength and uncertainty | Lecture decks, chapter 1-2 homework, review p. 2, computational problems 1-7 |
| Quantum mechanics and bands | Wavefunction versus probability; normalization; infinite and finite wells; region-by-region wavefunctions and boundary conditions; tunneling; band formation; E-k curvature, effective mass, group velocity, and density of states | Exam 1, Quiz 3, chapter 3 homework, review p. 3, computational problems 8-14 |
| Carrier statistics and doping | Available states versus occupied states; Fermi-Dirac occupancy; effective densities of states; intrinsic Fermi level; donors and acceptors; charge neutrality and compensation; temperature regimes and degeneracy | Exam 2, doping/statistics lectures, formula packet, review p. 4, computational problems 15-18 |
| Drift, diffusion, and measurements | Conventional-current signs; conductivity and resistivity; mobility and scattering; total impurity density versus net doping; Einstein relation; gradients at equilibrium; Hall measurements; resistor design | Exam 2, chapter 5 homework, diffusion/drift lectures, review p. 5, computational problems 19-22 |
| Excess carriers and ambipolar transport | Pair generation, low-level injection, continuity, steady-state buildup and exponential decay, recombination, diffusion length, dielectric relaxation, coupled carrier motion, and Haynes-Shockley pulses | Exam 3, chapter 6 homework, lectures 25-28, review p. 6, computational problems 23-30 |
| Equilibrium and biased p-n junctions | Fermi-level alignment; band diagrams; fixed space charge; field and potential profiles; built-in voltage; depletion widths and charge balance; capacitance; breakdown and reach-through; inverse design from a peak-field limit | Exam 3, junction quiz keys, chapter 7 homework, review pp. 7-8, computational problems 31-37 |
| Minority injection and diode current | Equilibrium minority densities; forward-bias edge concentrations; exponential excess profiles; diffusion-current contributions; saturation current; ideal diode law and ideality factor | Later p-n diode lectures, lectures 36 and 39, review p. 9, computational problems 38-40 |

Use [MATERIALS.md](MATERIALS.md) for links to each original source. The uploaded textbook supports the derivations; the formula packet supplies equations and constants. The EE4273 logical/physical-topology handout is retained because it was among the uploads, but its subject is outside the semiconductor topic map.

## The three prior exam patterns

| Exam | Calculation patterns | Conceptual emphasis |
| --- | --- | --- |
| 1 | Set up the Schrödinger equation in three regions; extract electron/hole effective masses from E-k curves | Well width and energy scaling; ground versus first excited state; nodes; curvature versus slope; density of states; atomic overlap and bands |
| 2 | Infer a bandgap from resistivities at two temperatures; design a compensated-semiconductor resistor using mobility data | Intrinsic/doped material; Fermi level; mass action and its assumptions; ionization and temperature regimes; mobility |
| 3 | Calculate ambipolar mobility/diffusion; design a junction from a peak-field constraint | Junction bias and capacitance; transport and recombination; Einstein relation; interpretation of Hall and Haynes-Shockley measurements |

In the computational packet, start with **10 and 12** for Exam 1, **18 and 19** for Exam 2, and **25 and 36** for Exam 3. These are new practice problems in the old formats; their numerical values do not replace the values in the original exams.

## Using the flashcards

| Deck section | Cards |
| --- | ---: |
| Crystals, quantum mechanics, and bands | 56 |
| Carrier statistics, doping, and transport | 43 |
| Excess carriers and ambipolar transport | 27 |
| PN junctions, bias, and breakdown | 29 |
| Minority injection and the diode equation | 17 |
| **Total** | **172** |

The 25-card Past-exam sampler is a subset of these 172 cards. The deck includes four multiple-choice cards and five illustrated answers. Give your explanation before revealing the answer. Use **Review again** when either the verdict or the reasoning was incomplete, then revisit the missed-card filter. Space reveals/hides answers, and the arrow keys move between cards.

## Clarifications from the study discussions

### Quantum-region amplitudes

For a propagating region, write `psi_j = A_j exp(i k_j x) + B_j exp(-i k_j x)`. Under the usual time dependence, A represents a right-moving wave and B a left-moving wave. With incidence only from the left, Region III has no incoming wave from the far right, so `B_3 = 0`. Reflection at the entrance to Region III travels back into Region II and is included in `B_2`; setting `B_3 = 0` does not remove that reflection. In a classically forbidden region, the exponential terms describe decay/growth rather than separate traveling waves.

### Effective mass

The formula `1/m* = (1/hbar^2) d^2E/dk^2` uses curvature. Zero slope at a conduction-band minimum means zero group velocity there, not zero effective mass. A valence-band electron has negative curvature near a maximum; the corresponding hole has positive effective mass. If an exam asks for `m*/m_0`, take the reciprocal of the curvature expression and then divide by the free-electron mass.

### Resistivity and bandgap

In the original Exam 2 example, the resistivities are given as 50 ohm-cm at 300 K and 5 ohm-cm at 330 K. Their conductivities are 0.020 and 0.20 S/cm. For intrinsic conduction with constant mobilities, the hot/cold intrinsic-density ratio is therefore `(1/5)/(1/50) = 10`. With fixed density-of-states masses and bandgap, use `n_i(T) = A T^(3/2) exp[-E_g/(2 k_B T)]`, retain the temperature prefactor, and solve the ratio equation for the bandgap. A calculator solve is useful after the physical setup is shown.

### Degenerate material and mass action

The follow-up on flashcard 68 asked whether increasing donors still raises electrons and lowers holes in degenerate material. In the usual fixed-band picture, the direction of the change follows the upward Fermi-level shift. The simple relation `n_0 p_0 = n_i^2` and exact inverse proportionality come from nondegenerate Boltzmann statistics. Use Fermi-Dirac statistics in degenerate material; doubling the electron concentration no longer guarantees halving the hole concentration. The card explicitly states the nondegenerate assumption.

### Qualifications to old-key wording

- **Near 0 K:** an intrinsic semiconductor's conduction band is empty at 0 K in the usual model. Freeze-out refers to dopants remaining unionized at low temperature; it is a related but different explanation for doped material.
- **Thermal excitation in GaAs:** at room temperature the intrinsic population can be very small but finite. Distinguish a negligible concentration from a claim that excitation is impossible.
- **Hall effect:** in the one-dominant-carrier model, the Hall sign distinguishes electron-dominated and hole-dominated conduction. More general two-carrier cases require care.
- **Haynes-Shockley:** use pulse area for total surviving carriers. Peak height alone also changes when diffusion broadens the pulse; using it as carrier count requires a fixed-width or fixed-shape assumption.

The original keys remain in the repository. These qualifications help explain the assumptions rather than silently changing the supplied sources.

## A study sequence

1. Take the Past-exam sampler and explain each answer aloud or on paper.
2. Use the full deck's topic filters for weak areas, then solve the corresponding computational problems from a blank page.
3. Work the six old-exam calculation styles listed above, showing the setup before using a calculator.
4. Attempt the review packet's 100-point practice final on pp. 10-11 and grade using pp. 12-14.
5. Finish with the four cumulative setups on review p. 16, the remaining later-diode problems, and your missed flashcards.

This sequence uses the course materials and the format described in the study chats; it is not an official prediction of the final's questions or permitted resources.
