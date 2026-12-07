# Coherently routing the exchanged blocks

Alice and Bob each hold one register of dimension $`D\ge 2`$ for each of $`B`$ blocks. They want the signs of the commuting exchanges $`F_1,\ldots,F_B`$ and the corresponding projected quantum state, with each register returned to its original lab. Each protocol uses local quantum operations, classical messages and a fixed initial supply of Bell pairs. All rates below count that supply, including the entanglement used for control. The data may be entangled across blocks, across labs and with an unrestricted reference.

## The control and the measurement

Write $`s\in\{0,1\}^B`$ for a subset, $`F_s=\prod_{j:s_j=1}F_j`$ for its exchange and $`y_j=0,1`$ for the reported signs $`+1,-1`$. Fix $`0\le k\le B`$, $`G=\{s:|s|\le k\}`$ and $`T=|G|`$. The labs prepare a shared control and apply each exchange under its own label.

```math
|C_G\rangle=\frac{1}{\sqrt T}\sum_{s\in G}|s\rangle_A|s\rangle_B,
\qquad |s,s\rangle|\psi\rangle\longmapsto |s,s\rangle F_s|\psi\rangle .
```

Both labs measure their controls in the $`X`$ basis, obtaining bit strings $`a,b`$. They exchange the strings and put $`y=a\oplus b`$ in their output registers. For fixed $`a,b`$ the operator on the data is $`2^{-B}T^{-1/2}\sum_{s\in G}(-1)^{y\cdot s}F_s`$. There are $`2^B`$ fine-grained records for each $`y`$, each with the same operator. After discarding the individual records the unnormalized output for $`y`$ is $`K_y\rho K_y^\dagger`$, with

```math
K_y=\frac{1}{\sqrt{2^BT}}\sum_{s\in G}(-1)^{y\cdot s}F_s,
\qquad \sum_y K_y^\dagger K_y=I.
```

For the normalization, summing $`(-1)^{y\cdot(s+t)}`$ over $`y`$ leaves only $`s=t`$. For $`k=B`$ the Fourier sum factors into the joint projector $`P_y=2^{-B}\prod_{j=1}^B(I+(-1)^{y_j}F_j)`$. Thus the whole instrument is the Lüders measurement, preserving all coherence within a joint eigenspace. For $`k\lt B`$ the same formula for $`K_y`$ defines the approximate instrument on all inputs, including after tensoring with the identity on a reference.

## Why a fixed bank suffices

Each lab allocates $`k`$ transport slots initialized to $`|0\rangle`$. At position $`j`$, let $`t`$ be the number of selected positions before $`j`$. If $`s_j=1`$ and $`t\lt k`$, the lab swaps data block $`j`$ into slot $`t+1`$. Implement this scan reversibly from the local label. For every $`s\in G`$, the occupied slots now hold the selected data in increasing block order. The other slots hold the common dummy.

Alice teleports the entire bank to Bob, and Bob teleports his bank to Alice. They correct both teleportations and reverse their local packing circuits on the incoming banks, using the same controls. In branch $`s`$ the data undergo $`F_s`$, and both banks end in $`|0\rangle^{\otimes k}`$. These statements hold on each computational label, so the circuit implements their coherent sum. Corrected teleportation implements the identity channel on its message and has a uniformly random Bell-measurement transcript independent of the message and its reference. The number of slots and the lengths of the messages are fixed before the inputs arrive.

The same physical circuit, with the same fixed bank, implements all labels in $`G`$. To compare it with the ideal instrument on a common control space, one may instead use a mathematical processor that implements every controlled $`F_s`$ and then measures the controls. Its restriction to $`G`$ agrees exactly with the bank circuit. Its action on the full uniform control is the desired instrument. This comparison handles coherence between the retained and omitted labels.

## Exact error of this truncation

Let $`Z\sim\mathrm{Binomial}(B,1/2)`$. The squared overlap of $`|C_G\rangle`$ with the full control is $`T/2^B=\Pr[Z\le k]`$. For any input and reference, the two controls enter the same mathematical processor, so contractivity bounds the half-diamond distance of the instruments by $`\sqrt{\Pr[Z>k]}`$.

This bound is attained. Give Alice $`|0\rangle`$ and Bob $`|1\rangle`$ in each block. The $`2^B`$ strings $`F_s|\psi\rangle`$ are mutually orthogonal. Both instruments give each $`y`$ probability $`2^{-B}`$. Conditional on $`y`$, the outputs are two normalized signed sums of these orthogonal strings, with overlap $`\sqrt{T/2^B}`$. Since $`y`$ is classical and the probabilities agree, the flagged trace distance is the common conditional pure-state distance. Consequently

```math
\tfrac12\|\mathcal M_{G}-\mathcal M\|_\diamond
=\sqrt{2^{-B}\sum_{j=k+1}^{B}\binom Bj}.
```

The equality concerns the error of this circuit at every finite $`B,D,k`$. Optimality among all protocols at a given entanglement exponent is a separate converse. For $`B=1,k=0`$ this circuit returns the undisturbed data and a fair random sign, with error $`1/\sqrt2`$.

## Schmidt-rank budget

A maximally entangled state of rank $`T D^{2k}`$ factors locally into three maximally entangled states of ranks $`T,D^k,D^k`$. Map the control basis of size $`T`$ to the good subsets in lexicographic order in both labs. Use the remaining two factors for generalized teleportation of a whole bank in each direction. This achieves the [finite-block frontier](finite-block-frontier.md) upper bound with rank $`T D^{2k}`$. If the supply is counted in qubit Bell pairs, $`\lceil\log_2(TD^{2k})\rceil`$ pairs can be converted deterministically to that rank by pure-state majorization. Its Schmidt vector is uniform on a subspace of the supplied rank. The following implementation gives explicit local polynomial costs with the simpler Bell-pair budget used for the growing-block rates.

## Resource counts and a local implementation

The following counts give one implementation. Let $`q=\lceil\log_2 D\rceil`$, $`z=\lceil k\log_2 D\rceil`$ and $`\ell=\lceil\log_2(B+1)\rceil`$. Use a logical qudit encoding with $`q`$ physical qubits per block. The bounds use elementary reversible gates and parameterized single-qubit rotations; the form of their synthesis error is given below.

| Operation | Local procedure | Resources |
|---|---|---|
| Prepare the two coherent labels | Alice prepares one label locally, copies its bits with CNOTs to fresh local qubits and teleports that copy to Bob. | At most $`B`$ Bell pairs and $`2B`$ classical bits. |
| Form a uniform label in $`G`$ | Precompute suffix counts $`N(t,j)=\sum_{i=0}^{\min(t,j)}\binom ti`$ with $`N(t,j)=0`$ for $`j\lt 0`$. With $`t`$ unassigned bits and remaining capacity $`j`$, set the next bit to one with squared amplitude $`N(t-1,j-1)/N(t,j)`$. Track the prefix weight reversibly and erase the counter from the final label. | $`O(B(k+1))`$ controlled rotations, $`O(B(k+1)\ell)`$ reversible bit operations and $`O(\ell)`$ working qubits beyond the labels and copies. The precomputed table has $`O(B(k+1))`$ entries of at most $`B+1`$ bits. |
| Pack and unpack | Compare the running weight with each slot number, control the $`q`$ bitwise swaps on the equality and selection bit, then update the counter. The inverse circuit uses the retained label. | Per lab $`O(B(k+1)(q+\ell))`$ local reversible gates, $`kq`$ transport qubits and $`O(\ell)`$ scan workspace. |
| Exchange packed banks | Reversibly encode the $`k`$ base-$`D`$ digits in a $`z`$-qubit integer, teleport that register and decode it. For power-of-two $`D`$ the bank is already in that encoding. | $`2z`$ Bell pairs and $`4z`$ classical bits over both directions. For general $`D`$, reversible schoolbook multiplication and division by the public constant $`D`$ suffice in $`O((k+1)(kq+1)^2)`$ gates and $`O((k+1)(kq+1))`$ temporary qubits per lab, allowing stored intermediate integers for uncomputation. |
| Read the controls | Apply local Hadamards, measure and exchange the local $`X`$ outcomes. | $`2B`$ one-qubit measurements and $`2B`$ classical bits across the two directions. |

The control preparation is deterministic. The two probabilities from a reachable suffix sum to one by Pascal's identity, and multiplying the conditional amplitudes gives the same $`1/\sqrt T`$ for every complete good string. Unreachable control values may use the identity rotation. The $`k=0`$ circuit requires no teleported labels or data, since the unique label is public. For $`k=B`$, Bell pairs directly prepare the two full labels. Haar randomness, postselection and a coherent random-access memory are unnecessary for this construction.

In the parameterized-gate model this gives an initial supply of at most $`B+2\lceil k\log_2D\rceil`$ Bell pairs and $`4B+4\lceil k\log_2D\rceil`$ classical bits. The local gate count is polynomial in $`B,k,\log D`$. On a fixed universal gate set, synthesizing $`N_{\rm rot}`$ rotations to operator error at most $`\eta/N_{\rm rot}`$ adds at most $`\eta`$ to the half-diamond error by the telescoping bound. Rotation precision increases the local gate count by a polylogarithmic factor in $`N_{\rm rot}/\eta`$. The exact error above uses the mathematical rotations.

For growing $`B`$, choose $`k=\min\{B,\lceil B/2+B^{2/3}\rceil\}`$. Hoeffding's inequality bounds the half-diamond error by $`\exp(-B^{1/3})`$ whenever the cap is inactive. For $`B=m,D=4^m`$, divide the Bell count by $`m^2`$ to obtain $`2+O(m^{-1/3})`$ ebits per original pair. For $`B=n,D=4`$, it gives $`3+O(n^{-1/3})`$. The additional $`B`$ Bell pairs pay for the coherent record of the selected exchanges.
