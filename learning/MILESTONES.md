# Thirty milestones in exchange measurement

Alice and Bob can test whether swapping their registers would multiply the joint state by a plus or minus sign. They must return the state that this measurement prepares. How does the entanglement bill change when each lab replaces one large register with several smaller ones and requests a separate sign for each block?

The first ten milestones assemble the operational problem from a single pair. The next twenty follow two arguments that meet at the answer. One builds an apparatus that uses a limited number of transport slots. The other uses the state the apparatus returns to certify how much entanglement it needed. The [Watrous bridge](WATROUS_BRIDGE.md) identifies one source for the background and develops a two-block example.

## Background and preliminaries

### M01 Two laboratories and a reference

**Question.** What can the apparatus touch? **Target.** Draw a cut with Alice's registers on one side and Bob's on the other. An external reference can retain correlations with both. The target acts as the identity on that reference.

**Connection.** This fixes the space on which the error guarantee will be tested. Start here. [Model](../science/model.md) · [Watrous §§2.1.2–2.1.3][w2]

### M02 Exchange of one pair

**Question.** What does a negative exchange sign describe? **Target.** Apply the swap to the sum and the difference of two reversed basis strings. Their signs are opposite although their computational-basis probability distributions agree.

**Connection.** M01 assigns one register to each lab. Exchanging those registers now defines an observable with two eigenspaces. [Model](../science/model.md) · [Watrous §7.1.1][w7]

### M03 A sign and a state update

**Question.** What must each lab receive after the sign is measured? **Target.** Given a state vector, apply the projector for the observed sign, obtain its probability from the squared norm and normalize the projected vector. Superpositions inside the observed sector survive.

**Connection.** M02 supplies the eigenspaces. Their projectors specify the full measurement instrument, including the part a second experiment can inspect. [Model](../science/model.md) · [Watrous §§2.2.2, 2.3.1][w2]

### M04 Combining two signs

**Question.** What survives a single measurement of the product sign? **Target.** Consider a superposition of two states whose local swap eigenvalues are respectively (++), (−−). A positive product sign leaves that superposition intact. Recording both individual signs and forgetting them turns it into a mixture.

**Connection.** Use M03 twice to locate the off-diagonal terms lost by the finer instrument. This example motivates all three choices of resolution. [Worked example](WATROUS_BRIDGE.md#two-ways-to-obtain-a-positive-sign) · [Model](../science/model.md)

### M05 Accounting across the cut

**Question.** Which operation uses a shared resource? **Target.** Distinguish a Bell pair shared across laboratories from a maximally entangled pair prepared within one lab. One shared Bell pair is one ebit. A maximally entangled state of Schmidt rank K represents log₂ K ebits in the rank convention.

**Connection.** In M01's layout local memory and classical messages are free. These conventions fix the unit for both the protocol and the converse. [Model](../science/model.md) · [Watrous §§6.1.2, 6.2.1][w6]

### M06 Corrected teleportation

**Question.** How can one transport slot carry a block entangled with other registers? **Target.** Follow a teleportation measurement, its communicated label and the local correction. The corrected channel acts as the identity on the transmitted register and preserves its reference correlations.

**Connection.** M01 and M05 turn the textbook identity channel into a priced primitive. Exchanging a D-dimensional register in each direction costs a total of 2 log₂ D ebits in the rank convention. [Coherent routing](../science/coherent-routing.md) · [Watrous §6.3.1][w6]

### M07 Schmidt rank and a witness

**Question.** What can low rank tell us about an approximate output? **Target.** A rank-K pure state has squared overlap at most K/R with a maximally entangled vector of rank R for K at most R. The same linear test bounds mixtures of such states. Apply the singular-value decomposition to see where flat Schmidt weights enter.

**Connection.** M05 bounds initial rank. Local operations, even conditioned on a classical transcript, preserve the rank bound on each pure component. This enables a converse for entanglement-assisted protocols. [Finite-block frontier](../science/finite-block-frontier.md) · [Watrous §6.2.1][w6]

### M08 Error with an entangled reference

**Question.** How can an error on one test state constrain a whole device? **Target.** Half the diamond norm is a supremum over reference-assisted inputs. Any one probe supplies a lower bound. Replacing only a fixed auxiliary state in an otherwise identical circuit gives a uniform upper bound by trace-distance contractivity.

**Connection.** M01 and M06 explain the reference. These two uses of the same norm will furnish the two directions of the frontier. [Model](../science/model.md) · [Watrous §§3.3.1–3.3.3][w3]

### M09 Entropy in a recorded ensemble

**Question.** Why can revealing a classical branch help certify entanglement? **Target.** For pure bipartite states with locally readable, matching flags, the entanglement of formation is the probability-weighted mean of their Schmidt entropies. Reading the flags is local, and preparing that ensemble attains the mean.

**Connection.** M03 and M05 identify flags and the cut. Entropy supplies a second lower bound, suited to many blocks. [Resolution cost](../science/resolution-cost.md) · [Watrous §§5.2.1–5.2.2][w5] · [Exercise 6.3][w6]

### M10 The complete simulation task

**Question.** Which apparatuses can be compared on the same inputs? **Target.** Specify a partition, the returned quantum registers, one copy of every reported sign at each lab, an initial entanglement budget and a half-diamond error tolerance. All data registers are available in parallel. Inputs may have arbitrary correlations.

**Connection.** M01–M09 give meaning to an achievable cost and to a lower bound. Changing the partition changes the instrument even when classical outcomes can be postprocessed. [Model](../science/model.md) · [Watrous §§6.1.2–6.1.3][w6]

## Narrative and innovation

### M11 Expand a joint projector

**Question.** Which permutations combine to select a sign string? **Target.** Multiply the two-term spectral projector of each block. Each term swaps the blocks in a subset and carries the product of the corresponding requested signs.

**Connection.** M02–M04 identify the joint sectors. The expansion rewrites each sector as a coherent sum of physical routings. [Coherent routing](../science/coherent-routing.md) · [Watrous §7.1.1][w7]

### M12 Share the subset coherently

**Question.** Why would shared random bits give the wrong operation? **Target.** Randomly choosing a subset gives a mixture of permutation channels. A uniform state with the same subset label in each lab still contains the relative phases needed to form the projector.

**Connection.** M05 accounts for the shared control. M11 explains why its coherences must survive the subsequent exchanges. [Coherent routing](../science/coherent-routing.md)

### M13 Pack the selected blocks

**Question.** How can the same transport bank implement different subsets? **Target.** For every control label, apply a reversible local permutation that moves the selected blocks into successive slots. Fill remaining slots with identical pure dummies. Each lab can undo the routing from its retained control.

**Connection.** M06 and M12 combine to implement a controlled family of permutations with a fixed number of slots. [Coherent routing](../science/coherent-routing.md)

### M14 Hide the route in the transcript

**Question.** What would a route-dependent classical message do to the interference? **Target.** Measuring the occupancy would reveal the subset. Sending the same number of slots on every branch gives the same transcript distribution. Each corrected teleportation outcome acts with the same scalar factor on all data amplitudes.

**Connection.** M12–M13 require the subset to survive coherently through two-way transport. Register equality after correction alone would leave the role of the environment unexplained. [Coherent routing](../science/coherent-routing.md) · [Watrous §6.3.1][w6]

### M15 Turn the controls into signs

**Question.** Which measurement joins the different routes into a projected output? **Target.** Both labs measure the controls in the binary Fourier basis, equivalently the X basis on each control qubit. Bitwise parity of the two local strings supplies the signs. For a fixed parity, each compatible transcript produces the same projector up to normalization.

**Connection.** M11–M14 have supplied all amplitudes and protected their phases. This final interference implements the exact instrument, including its returned state. [Coherent routing](../science/coherent-routing.md)

### M16 Limit the transport capacity

**Question.** How does a budget of k slots change the shared control? **Target.** Prepare a normalized uniform superposition of subsets of size at most k. This caps every route at k blocks. If there are N allowed subsets, a maximally entangled control of rank N suffices. Its cost is log₂ N, at most one ebit per block. The transport cost is 2k log₂ D.

**Connection.** M12 and M13 make a single approximation possible before the data arrive. Occupancy can fluctuate while the initial budget is deterministic. [Coherent routing](../science/coherent-routing.md)

### M17 Price the omitted amplitudes

**Question.** Why does the tail probability appear under a square root? **Target.** Under uniform subset sampling, its size has a fair binomial distribution. The squared overlap of the full and truncated control states is the retained probability. Their half trace distance is the square root of the omitted probability.

**Connection.** M08 and M16 bound the error for all inputs at once. The squared overlap and the trace-distance error have different operational units. [Coherent routing](../science/coherent-routing.md) · [Watrous §3.2.1][w3]

### M18 Inspect two blocks by hand

**Question.** What happens when two blocks share one transport slot? **Target.** List the four subsets. Only the double exchange is omitted, with weight one quarter. On local orthogonal data the four routed strings are mutually orthogonal. The resulting half trace distance is one half.

**Connection.** M15–M17 give an attainable example of the truncation error. Proving optimality over *every* apparatus requires a different input and argument. [Worked example](WATROUS_BRIDGE.md#one-transport-slot-for-two-blocks) · [Finite-block frontier](../science/finite-block-frontier.md)

### M19 Select a probe that charges crossings

**Question.** What input makes exchanging a block create entanglement across the laboratory cut? **Target.** Locally entangle each data register maximally with a reference left in the same lab. The identity route leaves their joint state product across labs. The swap route creates two cross-lab pairs, with combined Schmidt rank D².

**Connection.** M05, M06 and M08 explain why the probe costs zero shared ebits to prepare yet tests the full instrument. [Finite-block frontier](../science/finite-block-frontier.md) · [Watrous §2.2.2][w2]

### M20 Separate the common Schmidt direction

**Question.** Why are the identity and swapped probe vectors only nearly orthogonal? **Target.** Their normalized inner product is 1/D. Remove that component from the swapped vector. Its normalized remainder has D²−1 equal Schmidt weights and local supports orthogonal to the identity vector.

**Connection.** M07 and M19 give the one-block decomposition that turns a coherent sum over exchanges into a sequence of rank thresholds. [Finite-block frontier](../science/finite-block-frontier.md)

### M21 Organize the probe into shells

**Question.** Why does a term involving j remainders have such large rank? **Target.** Tensor the one-block decomposition over B blocks. The locally orthogonal supports identify which factors contain the remainder. For j such factors the flat Schmidt rank is (D²−1) raised to j.

**Connection.** M20 and the product rule for Schmidt coefficients connect a subset size to a lower bound on the rank needed to reproduce it. [Finite-block frontier](../science/finite-block-frontier.md)

### M22 Exclude high-shell amplitude

**Question.** Can mixing or adaptive classical communication hide an insufficient rank budget? **Target.** Apply M07 on each high shell. At fixed B, there are only finitely many subsets. An initial rank that is little-o of D raised to 2(k+1) has vanishing overlap with the normalized target component above shell k.

**Connection.** M07 and M21 turn the instrument-independent resource restriction into a statement about a single output vector in each recorded branch. [Finite-block frontier](../science/finite-block-frontier.md)

### M23 Recover the square-root converse

**Question.** Why is counting missed probability insufficient for the sharp error? **Target.** For each flag keep the normalized low- and high-shell target vectors as two orthogonal logical levels. A channel used by the mathematical observer sends the other directions to the low level. The ideal state retains an off-diagonal amplitude between the levels. The simulated state's high-level population vanishes.

**Connection.** M08 and M22 permit this global test of the reported channel. The distance to the low level tends to the square root of the ideal high-level probability. [Finite-block frontier](../science/finite-block-frontier.md) · [Watrous §§3.1.1, 3.2.1][w3]

### M24 Interpret the fixed-block threshold

**Question.** Which resources are equivalent at leading order as the block dimension grows? **Target.** At fixed B, a rank budget of order D raised to 2k suffices for the k-slot construction. Budgets little-o of D raised to 2(k+1) cannot asymptotically improve its limiting binomial-tail error. At a prescribed tolerance, pick the first k whose tail error meets it. The leading cost is 2k log₂ D, with an additive bounded term.

**Connection.** M16–M23 join construction and converse into the error frontier. The proof held the number of shells fixed during the large-D limit. [Finite-block frontier](../science/finite-block-frontier.md)

### M25 Read the flagged Schmidt spectrum

**Question.** How much entanglement survives one exact sign measurement on the probe? **Target.** The plus probability is (1+1/D)/2 and the minus probability is its complement. In either branch one Schmidt weight equals that branch's probability. The opposite probability is divided equally among D²−1 other weights.

**Connection.** M09 and M20 turn the normalized state in each sign branch into an entropy with one binary contribution and one flat multiplicity contribution. [Resolution cost](../science/resolution-cost.md) · [Watrous §5.2.1][w5]

### M26 Add the block entropies

**Question.** What permits addition of the probe bound when B grows? **Target.** Read the local flags on the ideal probe and condition on their string. Each conditional state is a product of pure block states, so the conditional entropies add. An entanglement-of-formation continuity bound accounts for imperfect simulation and the growing output dimension.

**Connection.** M08, M09 and M25 produce a many-block converse. This argument handles the changing B that was held fixed in M24. [Resolution cost](../science/resolution-cost.md) · [Literature](../science/literature.md)

### M27 Compare partitions on identical input data

**Question.** How do the parameters change without changing the physical data? **Target.** Take m² four-level pairs. One block has local dimension 4 raised to m². With m equal blocks, each has dimension 4 raised to m. With m² blocks, each has dimension four. Divide each budget by m².

**Connection.** M10 sets the common denominator. M24–M26 identify which converse fits each scaling. [Model](../science/model.md) · [Resolution cost](../science/resolution-cost.md)

### M28 Solve the global and intermediate rates

**Question.** How can measuring more signs first lower the cost? **Target.** One global sign requires four ebits per original pair at vanishing error. With m blocks the subset size concentrates near m/2. Packing slightly more than half the blocks brings the transport bill to two ebits per pair, and the flagged-probe entropy supplies the matching lower bound.

**Connection.** M17, M24, M26 and M27 explain why a single enormous potential exchange costs more than many exchanges whose total size concentrates. [Resolution cost](../science/resolution-cost.md)

### M29 Bound the finest measurement

**Question.** Why does the cost increase again when every four-level pair has its own sign? **Target.** The free local probe of M25 gives about 2.78579 ebits per pair at D=4. Adding a small negative amplitude on the flat Schmidt component changes the sign probabilities. Subtract the input’s entanglement from the flagged output’s mean entanglement. With squared amplitude 1/1024 the lower bound improves to 2.8005772155… ebits per pair. Typical packing gives an upper bound of three, including the controls.

**Connection.** M25–M28 separate an explicit attainable rate, a certified necessary rate and the strict comparison they imply. [Resolution cost](../science/resolution-cost.md)

### M30 Explain the inversion

**Question.** What property of a nondestructive measurement accounts for the complete ordering? **Target.** On the same inputs the global rate is four, the intermediate rate is two, and the finest rate is at least 2.8005772155… and at most three. Its exact value remains open. Explain both changes using surviving coherence, the number of coherent routes that must fit in memory, and the entanglement carried by the returned state.

**Connection.** M04, M24 and M27–M29 meet in a single resource claim. State the benchmark in initial ebits per original pair, with all inputs simultaneously available and worst-case error tending to zero. [Resolution cost](../science/resolution-cost.md) · [Context and attribution](../science/literature.md)

[w2]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf
[w3]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf
[w5]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf
[w6]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf
[w7]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf
