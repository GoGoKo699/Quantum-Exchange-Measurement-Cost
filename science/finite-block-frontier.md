# The finite-block error frontier

Suppose Alice and Bob must measure all the exchange signs for $`B`$ disjoint pairs of blocks. Each block has local dimension $`D`$. How much error can they remove by paying for one more block to travel in each direction? At fixed $`B`$ and large $`D`$, each step is determined by a binomial tail.

We use the returned-state instrument $`\mathcal M_{B,D}`$, duplicated classical flags and initial entanglement budget of the [measurement model](model.md). Write $`K`$ for the Schmidt rank of the supplied maximally entangled state. Its cost is $`\log_2 K`$ ebits, with rounding up when the supply consists of qubit Bell pairs. Write $`e(\Lambda)=\tfrac12\lVert\Lambda-\mathcal M_{B,D}\rVert_\diamond`$.

## The frontier

For $`0\le k\le B`$, let

```math
N_k=\sum_{j=0}^{k}\binom Bj,
\qquad q_k=1-\frac{N_k}{2^B}.
```

**Theorem.** For every $`D\ge2`$, coherent routing of at most $`k`$ blocks in each direction achieves error exactly $`\sqrt{q_k}`$ with Schmidt rank at most $`N_kD^{2k}`$. For every fixed $`B`$ and $`0\le k\lt B`$, any sequence of LOCC simulators with $`K=o(D^{2(k+1)})`$ satisfies

```math
\liminf_{D\to\infty}e(\Lambda_D)\ \ge\ \sqrt{q_k}.
```

Consequently, for fixed error tolerance $`0\le\epsilon\le1`$, let $`k_\epsilon`$ be the least $`k`$ with $`\sqrt{q_k}\le\epsilon`$. The minimum initial entanglement obeys

```math
E_{B,D}(\epsilon)=2k_\epsilon\log_2D+O_{B,\epsilon}(1).
```

This includes an error tolerance equal to a step height. For $`k_\epsilon>0`$, the preceding threshold $`\sqrt{q_{k_\epsilon-1}}`$ strictly exceeds $`\epsilon`$. A sequence attaining that tolerance with rank divided by $`D^{2k_\epsilon}`$ tending to zero would contradict the converse, even along a subsequence. For $`k_\epsilon=0`$, the labs can return the input and report shared fair signs at zero entanglement cost.

## Achievability and an input attaining the error

The [coherent routing protocol](coherent-routing.md) prepares a shared uniform superposition of the $`N_k`$ subsets of size at most $`k`$. It teleports $`k`$ slots each way and reads out the subset control in the Fourier basis. The full and truncated control states have overlap $`\sqrt{N_k/2^B}`$. To compare them under a single physical channel, let that channel route every subset on its support, with enough transport slots for the full control. Restricted to the truncated control, it implements exactly the same instrument as the $`k`$-slot protocol. Contractivity of trace distance then gives $`e\le\sqrt{q_k}`$ on every input with arbitrary reference.

Choose two orthogonal local states $`|a\rangle,|b\rangle`$ and supply $`|a\rangle_A|b\rangle_B`$ in every block. Distinct exchanged subsets now produce orthogonal output strings. For each reported sign string the full and truncated instruments have equal outcome probability $`2^{-B}`$. Their conditional states are pure signed sums over $`2^B`$ and $`N_k`$ orthogonal strings, respectively, with overlap $`\sqrt{N_k/2^B}`$. Their conditional trace distance is $`\sqrt{q_k}`$ in every branch, proving equality. This input certifies the error of the construction for every $`D\ge2`$.

## A local probe for the converse

In each lab, maximally entangle the input block with a local reference. Let $`u`$ be this product of the two local Bell states and $`v`$ its image under exchange of the input blocks. Across the laboratory cut, $`v`$ has $`D^2`$ equal Schmidt coefficients. With $`c=D^{-1}`$ and $`m=D^2-1`$, one can write

```math
v=cu+\sqrt{1-c^2}\,w .
```

Indeed, contracting $`v`$ with Alice's local factor of $`u`$ leaves $`c`$ times Bob's local factor. These factors form a Schmidt pair for $`v`$. The remaining pairs form the normalized vector $`w`$, which has $`m`$ equal Schmidt coefficients and local supports orthogonal to those of $`u`$.

Set $`a_s=(1+sc)/2`$ for $`s\in\{+1,-1\}`$. The one-block outcome $`s`$ has probability $`a_s`$ and normalized conditional vector

```math
\frac{u+s v}{\sqrt{2(1+sc)}}
=\sqrt{a_s}\,u+s\sqrt{a_{-s}}\,w .
```

The $`B`$-block outcome $`y=(y_1,\ldots,y_B)`$ has probability $`\pi_y=\prod_i a_{y_i}`$. Expand its conditional vector in the product vectors $`e_T`$ with $`w`$ on the slots in $`T`$ and $`u`$ elsewhere. The squared amplitude for $`e_T`$ and its Schmidt rank are

```math
b_y(T)=\prod_{i\in T}a_{-y_i}\prod_{i\notin T}a_{y_i},
\qquad \operatorname{SR}(e_T)=m^{|T|}.
```

Each $`e_T`$ is flat on its Schmidt support. Different subsets have orthogonal supports **in each lab**. Thus we know the Schmidt coefficients of any coherent sum of these terms, including the normalized sum above the cutoff.

## Reading out the omitted component

Fix $`k\lt B`$. Let $`h_y=\sum_{|T|>k}b_y(T)`$. Let $`L_y`$ and $`H_y`$ be the normalized projections of the conditional vector onto $`|T|\le k`$ and $`|T|>k`$, including each term's original phase. Both exist for $`D\ge2`$. The largest squared Schmidt coefficient of $`H_y`$ is

```math
\lambda_y=\max_{|T|>k}\frac{b_y(T)}{h_y m^{|T|}}
\ \le\ \frac{[(1+c)/2]^B}{h_y m^{k+1}} .
```

On the local probe, every simulated conditional output has Schmidt number at most $`K`$. Each fine-grained local branch preserves the rank bound on its pure input, and averaging branches or discarding local workspaces preserves the corresponding mixed-state Schmidt-number bound. The weight of $`H_y`$ in such an output is at most $`K\lambda_y`$. This follows by maximizing squared overlap over rank-$`K`$ vectors, which gives the sum of the $`K`$ largest squared Schmidt coefficients, and then taking mixtures.

To compare the actual channel outputs, read one reported flag and discard any second copy. Conditional on $`y`$, apply a comparison channel that takes $`L_y,H_y`$ coherently to qubit states $`|0\rangle,|1\rangle`$ and resets their orthogonal complement to $`|0\rangle`$. This channel may act jointly on the two outputs and their references. It occurs only in the trace-distance comparison, after the simulator has delivered its outputs. The ideal conditional qubit is

```math
|z_y\rangle=\sqrt{1-h_y}\,|0\rangle+\sqrt{h_y}\,|1\rangle .
```

After forgetting the flag, the simulated qubit has population on $`|1\rangle`$ at most $`\min(1,K\max_y\lambda_y)`$, regardless of its flag distribution. Its trace distance from $`|0\rangle`$ is at most the square root of this population. The ideal qubit is $`\sum_y\pi_y|z_y\rangle\langle z_y|`$. Evaluating its distance from $`|0\rangle`$ and applying the triangle inequality gives a **finite-dimensional lower bound**.

```math
\begin{aligned}
\bar h&=\sum_y\pi_yh_y, &
g&=\sum_y\pi_y\sqrt{h_y(1-h_y)},\\
e(\Lambda)&\ \ge\ 
\max\left\{0,\sqrt{\bar h^2+g^2}
             -\sqrt{\min\{1,K\max_y\lambda_y\}}\right\}.
\end{aligned}
```

At fixed $`B`$, every $`h_y`$ tends to $`q_k`$ uniformly in $`y`$ as $`D\to\infty`$. The simulated term vanishes for $`K=o(D^{2(k+1)})`$, while the ideal term tends to $`\sqrt{q_k^2+q_k(1-q_k)}=\sqrt{q_k}`$. Keeping the coherence $`g`$ in the comparison qubit is essential. Measuring only its population would recover $`q_k`$.

## Checks and scope

* For $`B=1,k=0`$, the error of returning the input with a fair sign is $`1/\sqrt 2`$. Every smaller fixed tolerance requires $`2\log_2D+O_\epsilon(1)`$ ebits as $`D`$ grows.
* For $`B=2`$, the omitted probabilities at $`k=0,1,2`$ are $`3/4,1/4,0`$. The corresponding protocol errors are $`\sqrt3/2,1/2,0`$. In particular, error exactly $`1/2`$ can be attained with one bidirectional slot.
* An independent normalization check sums the joint flag and subset probabilities over the flags first. Each slot independently belongs to $`T`$ with probability $`\sum_s a_s a_{-s}=(1-c^2)/2`$. Thus $`\bar h`$ equals the upper tail above $`k`$ of a binomial variable with parameters $`B`$ and $`(1-D^{-2})/2`$.
* Direct singular-value decompositions of the normalized high-shell vectors at $`(B,D)=(2,2),(2,3),(3,2)`$ reproduce $`\lambda_y`$ for every flag and cutoff. Diagonalizing the conditional output difference on orthogonal inputs at the same sizes reproduces $`\sqrt{q_k}`$. The largest absolute discrepancy in these two checks was below $`3\times10^{-16}`$.
* The finite-dimensional inequality applies to every $`B,D,K`$ and can be weak. The sharp frontier takes $`D`$ to infinity with $`B`$ fixed and specifies the leading entanglement term. The rate for growing $`B`$ at fixed $`D`$ requires a separate argument.
