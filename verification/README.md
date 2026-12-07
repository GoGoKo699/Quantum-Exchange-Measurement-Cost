# Reproduce the finite checks

Run the verifier from the repository root with Python 3.10 or later and NumPy. A clean environment needs only NumPy.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install numpy
python scripts/verify_exchange.py
```

The verifier uses a fixed random seed for its complex reference-entangled test input. It constructs the two-way bank exchange directly and compares it with permutations of the data registers. It tests the outcome probabilities, the exact truncation error on an orthogonal input, and the Schmidt weights of the omitted terms for two qubit blocks, two qutrit blocks, and three qubit blocks.

The entropy calculation applies the data swap directly to the probe, projects each sign and computes its Schmidt weights by singular-value decomposition. It subtracts the entropy of the initial probe before comparing with the analytical gain.

| Check | Expected value, rounded |
|---|---:|
| Local maximally entangled input-reference pairs, block dimension 4 | 2.7857889696 ebits gained |
| Paid probe, block dimension 4, input weight 1/1024 | 2.8005772155 ebits gained |
| Three blocks of dimension 4096, one slot, initial rank equal to the squared block dimension | Half-diamond lower bound 0.7069846 |
| Limiting one-slot error for three blocks | 0.7071068 |

Finite matrix comparisons use a floating-point tolerance. The dimension-4096 example evaluates the finite-dimensional formula directly. The all-input guarantee, the LOCC converse and the limits for growing registers follow from the [routing proof](../science/coherent-routing.md), [finite-block proof](../science/finite-block-frontier.md) and [resolution comparison](../science/resolution-cost.md).
