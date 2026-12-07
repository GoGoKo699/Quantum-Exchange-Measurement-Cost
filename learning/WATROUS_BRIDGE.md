# From permutation projectors to the cost of exchange measurement

Alice holds two registers and Bob holds their partners. Both labs want a single answer: would exchanging both pairs multiply the joint state by a plus or minus sign? A second experiment will use the postmeasurement state. If the first apparatus secretly reads both individual signs, that second experiment may notice.

The educational anchor is **John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018)**. Section numbers below follow the author's 2018 prepublication manuscript. The author's page gives the publication details, errata and individual chapter PDFs. [Author's copy](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

## What to read

| Question in this project | Sections in Watrous | Use in the proof |
|---|---|---|
| What information does one run return? | [§§2.1.2–2.1.3, 2.2.2, 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Add a classical outcome to a quantum channel and retain the output registers. A local reference tests the channel on part of an entangled state. |
| Where do the exchange projectors come from? | [§7.1.1, Proposition 7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) | Averaging the identity and the transposition gives the symmetric projection. Giving the transposition a minus sign gives the antisymmetric projection. |
| What counts as a nonlocal resource? | [§§6.1.2, 6.2.1–6.2.2, 6.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) | A maximally entangled pair and a classical transcript implement teleportation. Schmidt rank restricts the entanglement of each pure output branch. |
| Which error applies to unknown correlated inputs? | [§§3.1.1, 3.2.1, 3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Trace distance tests the output on a specified probe. The completely bounded trace norm maximizes over inputs with a reference. |
| What accumulates across many reported signs? | [§§5.1.1, 5.2.1–5.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) and [§6.4, Exercise 6.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) | Use the entropy of the squared Schmidt coefficients on a pure branch. The convex roof and local monotonicity of entanglement of formation compare flagged mixtures with the initial Bell supply. |

## From the book's notation to the experiment

| Watrous | Here | Interpretation |
|---|---|---|
| Permutation operator on tensor factors | F on one pair of blocks | The data changes laboratories in a swapped branch. Explicit local reference registers remain at their original labs. |
| A measurement effect and a channel's Kraus operators | P for the observed exchange sector | The outcome probability is the trace of P times the state. The unnormalized returned density operator is P times the state times P. |
| Choi operator J of a channel | Unit vectors u and v for the identity and exchange routes | The probe uses *normalized* local maximally entangled pairs. For one block the total input dimension is D², so a normalized channel Choi state uses the book's Choi operator divided by D², up to register ordering. |
| Completely bounded trace norm | Diamond norm | The project uses one half of the norm of the difference between the implemented and ideal channels. The classical flags and both quantum outputs are included. |
| Entropy H of a reduced state | Entanglement in ebits | Use base-two logarithms. Across the lab cut, a pure state with rank K and uniform Schmidt weights carries log₂ K ebits. |

A *block* can contain many physical register pairs. Its dimension D is the dimension of **one lab's entire block**. A block of m four-level registers has dimension 4 raised to m. The cost comparisons at different resolutions always use the number of original four-level pairs as the denominator.

## Two ways to obtain a positive sign

Choose one normalized symmetric state S and one normalized antisymmetric state A for a single register pair. For example, on two qubits take S to be the sum of the basis states 01 and 10, normalized, and A to be their normalized difference. Consider two pairs prepared in the equal coherent superposition of SS and AA. Each component has global exchange sign +. A single global measurement therefore returns + with certainty and leaves the superposition intact.

Measuring the two individual signs gives either (++, SS) or (−−, AA), each with probability one half. Multiplying the signs always gives +. After the individual record is discarded, a projection back onto the original superposition succeeds with probability one half. After the global measurement that same projection succeeds with certainty. A later experiment can distinguish the instruments even after classical postprocessing makes their reported signs identical. [Model and returned outputs](../science/model.md#what-changes-under-refinement)

## One transport slot for two blocks

There are four potential routes: exchange neither block, the first, the second, or both. In the untruncated protocol Alice and Bob prepare equal coherent amplitudes for all four routes. Each lab uses its own copy of the route label to pack the data into transport slots. Corrected teleportations exchange the slots, and each lab puts the received data back in the appropriate position. Measuring both control registers in the X basis converts route phases into the two signs. The measurement retains the superposition selected by those signs. [Coherent routing](../science/coherent-routing.md#the-control-and-the-measurement)

With only one slot in each direction, the labs can route three of the four possibilities. They share a uniform control over those three routes. They use the same number of quantum slots and classical teleportation messages in every branch, including the route that exchanges neither block.

The squared overlap of the full control with this truncated control is 3/4. Their half trace distance is therefore 1/2. Using either control in the same circuit proves an error bound for every input. To see equality for this protocol, give Alice the basis state 0 and Bob the basis state 1 in each block. Each of the four routes produces a distinct output string. Conditional on any reported signs, the ideal output is a signed sum of four orthogonal strings. The truncated output is the corresponding normalized sum of three strings. Their squared overlap is again 3/4. [Error and the attaining input](../science/finite-block-frontier.md#achievability-and-an-input-attaining-the-error)

The binomial distribution counts equally weighted **routes** in the control. The protocol accepts arbitrary data states. On the particular lower-bound probe the sign probabilities depend on D.

## Reading the two lower bounds

**Fixed number of blocks.** Leave a local reference next to each input register. On this probe the identity route leaves the labs in a product state u. The exchanged route gives a maximally entangled vector v across the lab cut. Its overlap with u is 1/D. Removing just this common Schmidt direction from v leaves a flat component w of rank D²−1. With j such components in a tensor product the rank grows as the jth power of D²−1. The output thus reveals whether a protocol had enough shared rank for the components it was meant to preserve. [Local probe and Schmidt shells](../science/finite-block-frontier.md#a-local-probe-for-the-converse)

To measure the deficit, the proof maps the normalized low-rank and high-rank target components for each sign to the two levels of a comparison qubit. The ideal qubit keeps their relative phase. A resource with insufficient rank puts vanishing weight in the high level as D grows. Comparing the qubit states recovers the square root of the omitted binomial probability. The joint operation used in this comparison is available to the observer who tests the finished outputs. Alice and Bob's simulated instrument must still be implementable using local operations and classical communication. [Two-level comparison](../science/finite-block-frontier.md#reading-out-the-omitted-component)

**Growing number of blocks.** When the number of blocks grows, use the mean entanglement of the sign-conditioned probe states instead. Given the entire flag string, the probe output is a product of pure states. Each block's entropy contributes to the total. The continuity estimate in the proof tracks the changing local dimension, so the error allowance per original pair still vanishes. At fixed D=4 an entangled test input improves the lower bound. Starting with a small negative amplitude on w biases the sign probabilities in a favorable direction. Subtracting the input entanglement from the output certifies at least 2.8005772155… ebits per pair, compared with 2.7857889696… for the locally prepared probe. [Many-block entropy](../science/resolution-cost.md#average-entanglement-for-many-flags) · [Entanglement in the input](../science/resolution-cost.md#paying-for-entanglement-in-the-test-input)

The book supplies the permutation, distance and entanglement tools. The route truncation, the matching fixed-block converse and the nonmonotonic resolution comparison are developed in the scientific pages. With m² four-level pairs and error tending to zero, the global sign costs four ebits per original pair and m block signs cost two. For all individual signs the lower bound above and a constructive upper bound of three establish the second increase. The fixed-dimension optimum remains open. [Resolution theorem](../science/resolution-cost.md) · [Primary research and attribution](../science/literature.md) · [Thirty-milestone map](MILESTONES.md)
