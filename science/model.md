# Measuring exchange symmetry across two laboratories

Alice and Bob each hold one member of every pair of quantum registers. They want to measure whether exchanging their holdings in a specified block leaves the joint state symmetric or antisymmetric. After the measurement they will use the registers again. The requested operation therefore specifies both the reported sign and the joint state returned across the laboratories.

## The block instrument

Let each of $`n`$ original register pairs have local dimension $`d\geq 2`$. Partition the index set into $`B`$ equal blocks of $`b`$ pairs, so $`n=Bb`$. In each block the registers of either lab form a single $`D=d^b`$ dimensional system. Write $`F_j`$ for the unitary that exchanges block $`j`$ between the labs. These Hermitian unitaries commute. For a sign string $`s=(s_1,\ldots,s_B)\in\{+1,-1\}^B`$, define its joint spectral projector by

```math
P_s=\prod_{j=1}^B\frac{I+s_j F_j}{2}.
```

The $`P_s`$ are orthogonal and sum to the identity. A Lüders measurement reports $`s`$ with probability $`\operatorname{Tr}(P_s\rho)`$. Its unnormalized quantum output is $`P_s\rho P_s`$. Each lab receives a copy of the same classical flag, and each keeps the output registers bearing its original labels. The completely positive trace-preserving map is

```math
\mathcal M_{B,D}(\rho)
=\sum_s |s\rangle\langle s|_{Y_A}\otimes |s\rangle\langle s|_{Y_B}
       \otimes P_s\rho P_s.
```

On an eigenstate in a degenerate sector this map preserves every superposition within that sector. The same formula tensored with an identity channel describes inputs entangled with an external reference. The sign of a block is the product of the original pair signs in the block, since $`F_j`$ is the product of those pair swaps.

## What changes under refinement

Consider two pair swaps. Choose a normalized symmetric state $`|+\rangle`$ of one pair and a normalized antisymmetric state $`|-\rangle`$. The input

```math
|\psi\rangle=\frac{|+\rangle|+\rangle+|-\rangle|-\rangle}{\sqrt 2}
```

has positive product sign with certainty. A single product-sign measurement returns $`|\psi\rangle`$. Measuring both signs returns either $`|+\rangle|+\rangle`$ or $`|-\rangle|-\rangle`$. If the individual signs are discarded and their product is reported, the two procedures have identical flag distributions. Their returned quantum states on this input are at trace distance $`1/2`$. Refinement changes the task precisely because the coarser instrument must preserve the off-diagonal term connecting these two fine sectors.

## Operations, cost and error

All input pairs are present simultaneously. Each lab may introduce local ancillas, apply arbitrary local quantum operations, use local randomness and exchange unrestricted classical messages (LOCC). Quantum transmissions in a construction are realized by teleportation and charged to the initial shared entanglement. The resource starts independently of the data, with no additional shared entangled catalyst. Local ancillas and classical communication are free. All branches produce outputs, including any internal branches that the implementation would prefer to discard.

In Schmidt-rank units the initial resource is $`|\Phi_K\rangle=K^{-1/2}\sum_{i=1}^K |i\rangle_A|i\rangle_B`$. Its cost is $`\log_2 K`$ ebits. In the integer Bell-pair convention a budget of $`e`$ pairs supplies rank $`2^e`$. An arbitrary $`|\Phi_K\rangle`$ can be prepared from $`\lceil\log_2 K\rceil`$ Bell pairs by deterministic local conversion. When several transport registers are grouped into one, round the logarithm of their *joint* dimension. These roundings do not affect the rates below. For the dimension-four comparison the transport dimensions are powers of two.

For an implementation $`\mathcal N`$, use the half-diamond error

```math
e(\mathcal N)=\tfrac12\|\mathcal N-\mathcal M_{B,D}\|_\diamond
=\sup_{\rho_{ABR}}\tfrac12\big\|[(\mathcal N-\mathcal M_{B,D})\otimes\mathrm{id}_R](\rho_{ABR})\big\|_1.
```

The supremum can be taken on pure states with a reference of input dimension. Both flags and all returned quantum registers enter this norm. The reference may correlate different pairs. There are no intervening operations on data by the user during the parallel simulation. The task allows a protocol's internal classical subrecords to be discarded. The physical copy of the measurement flag is retained by each lab.

A rate in this account is the infimum of $`\limsup_{n\to\infty}(\log_2 K_n)/n`$ over protocols whose half-diamond error tends to zero on the specified sequence of partitions. Fixed-error results say explicitly which parameters and tolerances are held fixed. All logarithms and entropies use base two.

## How to check the costs

The [coherent routing construction](coherent-routing.md) implements a signed sum of block swaps while preserving its interference. The [resolution comparison](resolution-cost.md) proves the rates on one sequence of nested partitions. The [finite-block frontier](finite-block-frontier.md) instead fixes the number of blocks and sends their local dimension to infinity. The [literature comparison](literature.md) locates these tasks relative to distributed SWAP tests, measurement-cost converses and coherent control of network operations.
