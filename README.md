# Quantum Exchange Measurement Cost

How much shared entanglement do two laboratories need to measure whether their quantum registers are symmetric or antisymmetric under exchange, while keeping the projected state?

Take $`m^2`$ pairs of four-level registers, one register of each pair in each lab. The labs can measure the sign of a single exchange of the two entire strings, the sign of each equal block, or the sign of every pair. These are progressively finer measurements of commuting observables. Their entanglement cost first falls and then rises.

| Exchange signs returned to both labs | Shared Bell pairs per original register pair, as $`m`$ grows |
|---|---:|
| One sign for the entire string | **4** |
| One sign for each of $`m`$ blocks of $`m`$ pairs | **2** |
| One sign for every pair | **Between 2.80057 and 3** |

Both laboratories receive their quantum registers back. Error vanishes uniformly over all inputs, including those entangled with a reference. Multiplying individually measured signs gives the right block-sign probabilities. It also erases coherence between sign strings with the same product. That coherence must survive a block measurement. The exact rate for the finest measurement remains open. [Model](science/model.md) · [Rate proofs](science/resolution-cost.md)

## The cost of a transport slot

A shared coherent control selects a subset of blocks. Each lab packs the selected blocks into a fixed number of slots, teleports those slots to the other lab, restores their order, and reads the control in the X basis. Classical communication is free. A slot exchanges one block in each direction. The proof charges both teleportations and the entanglement in the control.

For $`B`$ equal blocks of local dimension $`D`$, allowing at most $`k`$ slots gives the following half-diamond error. Here $`X`$ has a binomial distribution with parameters $`B`$ and $`1/2`$.

```math
\varepsilon_k=\sqrt{\Pr[X>k]}.
```

The protocol uses at most $`B+2k\log_2 D`$ ebits up to integer rounding. For fixed $`B`$ as $`D`$ grows, a protocol that improves on this error by a fixed amount needs at least $`2(k+1)\log_2 D-O_B(1)`$ ebits (the constant also depends on the requested improvement). Thus the binomial tail determines the leading entanglement cost at each fixed error. [Construction and error witness](science/coherent-routing.md) · [Optimality and finite-dimension bound](science/finite-block-frontier.md)

## Read or reproduce the result

| Question | Starting point |
|---|---|
| What changes when a measurement reports fewer signs? | [Measurement model](science/model.md) |
| How can two laboratories route a superposition of different subsets? | [Coherent routing](science/coherent-routing.md) |
| Which part of the projected state forces the slot thresholds? | [Finite-block frontier](science/finite-block-frontier.md) |
| Why do the three rates differ? What improves the lower bound to 2.80057? | [Resolution cost](science/resolution-cost.md) |
| Which ingredients come from earlier work? | [Related work](science/literature.md) and [bibliography](references/references.bib) |
| How can I work through the proofs? | [Watrous bridge](learning/WATROUS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) |
| How can I reproduce the checks? | [Verification instructions](verification/README.md) and [reading guide](llms.txt) |

Run the numerical and finite checks from the repository root.

```bash
python3 scripts/verify_exchange.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
