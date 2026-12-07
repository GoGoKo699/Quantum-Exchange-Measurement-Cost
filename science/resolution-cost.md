# The entanglement cost falls and rises with sign resolution

Alice and Bob hold $`n=m^2`$ ququart pairs. They can measure the product of all exchange signs, the $`m`$ products in blocks of $`m`$ pairs, or all $`n`$ individual signs. Under the parallel, vanishing half-diamond error criterion of the [model](model.md), the rates in initial ebits per original pair obey

| Signs returned | Block count and dimension | Ebits per original pair |
|---|---|---:|
| Global product | $`B=1,\ D=4^n`$ | $`4`$ |
| Products in equal blocks | $`B=m,\ D=4^m`$ | $`2`$ |
| Every pair sign | $`B=n,\ D=4`$ | $`2.8005772155\ldots\ \leq R\leq 3`$ |

The strict ordering follows even though the exact individual-sign rate remains open. The proof uses two different probes of the resource. Schmidt rank detects the cost of even a small component of a single large exchange. Average entanglement detects the accumulation of many independent conditional states.

## The upper bounds

For one block, teleport Alice's entire register to Bob, measure the two projectors locally without refining either outcome, and teleport Alice's output register back. Bob sends her a copy of the sign. This implements the global measurement exactly with $`2\log_2 D=4n`$ ebits in this example.

For $`B`$ blocks, the [coherent routing protocol](coherent-routing.md) uses a common quantum control over subsets of size at most $`k`$, plus $`k`$ teleportations of a $`D`$-dimensional register in each direction. Its initial cost in the powers-of-two cases here is at most $`B+2k\log_2 D`$. The half-diamond error is at most the square root of the probability that a fair binomial variable with $`B`$ trials exceeds $`k`$. Choose

```math
k_B=\min\{B,\lceil B/2+B^{2/3}\rceil\}.
```

Then $`k_B/B\to 1/2`$ and the binomial upper tail tends to zero, for example by Chebyshev's inequality using variance $`B/4`$. For equal blocks of $`m`$ pairs the cost per original pair is at most $`1/m+4k_m/m\to 2`$. For the individual tests it is at most $`1+4k_n/n\to 3`$. The approximation concerns one joint channel on all the input registers.

## A local probe of the returned state

Attach local references $`A'`$ and $`B'`$ to a single block. Prepare $`u=|\Phi_D\rangle_{AA'}|\Phi_D\rangle_{BB'}`$, a product vector across the two labs. Write $`v=(F_{AB}\otimes I_{A'B'})u`$ for the result of exchanging the data. Each half of $`v`$ is maximally entangled with the opposite lab, so $`v`$ is maximally entangled of Schmidt rank $`D^2`$. Explicitly, in the order $`AA':BB'`$,

```math
v=\frac{1}{D}\sum_{i,j=1}^D |j,i\rangle\,|i,j\rangle,
\qquad \langle u|v\rangle=D^{-1}.
```

The maximally entangled vector $`v`$ has compatible local Schmidt bases in which $`u`$ is the product of the first basis vectors. In the displayed formula the map pairing the two bases is complex conjugation followed by interchange of the two indices. It sends $`|\Phi_D\rangle`$ to itself, and an orthonormal completion produces the remaining Schmidt terms. Consequently

```math
v=D^{-1}u+\sqrt{1-D^{-2}}\,w,
```

where $`w`$ is maximally entangled on locally orthogonal subspaces of dimension $`D^2-1`$. With $`p_s=(1+s/D)/2`$, sign $`s`$ occurs with probability $`p_s`$ and the normalized conditional output is

```math
\chi_s=\frac{u+s v}{2\sqrt{p_s}}
      =\sqrt{p_s}\,u+s\sqrt{p_{-s}}\,w.
```

Its nonzero Schmidt probabilities are $`p_s`$ once and $`p_{-s}/(D^2-1)`$ repeated $`D^2-1`$ times. Both branches have full Schmidt rank $`D^2`$. In particular **exact** simulation of one block requires initial rank $`D^2`$. Every fine-grained LOCC branch starts at rank at most $`K`$ and local operators and partial traces leave the output Schmidt number at most $`K`$. A pure target in a positive-probability classical branch must itself satisfy this bound. Joint teleportation gives the matching upper bound in rank units.

## The global lower bound at vanishing error

Test the unconditional quantum output with $`|w\rangle\langle w|`$. The ideal acceptance probability is

```math
q_D=\sum_{s=\pm1}p_s p_{-s}=\frac{1-D^{-2}}2.
```

Any simulated output from rank $`K`$ has acceptance probability at most $`K/(D^2-1)`$. Indeed, a normalized vector of Schmidt rank $`K`$ has squared overlap with a flat rank-$`r`$ entangled vector at most $`\min\{1,K/r\}`$, by projecting onto the left Schmidt support and applying Cauchy–Schwarz. Convexity gives the same bound for mixtures. The variational definition of trace distance now yields, for half-diamond error $`\epsilon`$,

```math
K\geq(D^2-1)(q_D-\epsilon).
```

For $`D=4^n`$ and $`\epsilon\to0`$, this requires $`\log_2 K\geq 4n-O(1)`$. Together with the exact upper bound this proves the first rate. At fixed error the [finite-block theorem](finite-block-frontier.md) gives the sharper threshold. For one block and rank $`o(D^2)`$, the optimum half-diamond error tends to $`1/\sqrt 2`$. A fair flag with untouched quantum output achieves this value for every $`D\geq2`$. To check the upper bound, split a pure reference-assisted input into its normalized sector components with probabilities $`p,1-p`$. In their span each of the two error blocks has trace norm $`\frac12\sqrt{1+4p(1-p)}`$, from its two eigenvalues of opposite sign (or one zero at an endpoint). Taking half the sum and maximizing over $`p`$ gives $`1/\sqrt2`$. The fixed-block converse recovers the same value from the coherent components of $`\chi_s`$.

## Average entanglement for many flags

For a mixed state, entanglement of formation $`E_F`$ is the minimum average entropy of entanglement over pure-state decompositions. It is monotone on average under LOCC. A mixture of pure states with a locally readable classical flag has $`E_F`$ equal to the average of their entanglements. The displayed ensemble gives one inequality. Reading the flag locally and applying monotonicity gives the reverse.

For $`B`$ copies of the local probe above, the ideal flagged state $`\omega`$ has independent outcomes and a product of pure conditional states. Applying the flag identity and additivity of entropy on products gives $`E_F(\omega)=B L(D)`$, where $`h_2`$ denotes binary entropy and

```math
\begin{aligned}
L(D)
 &=\sum_{s=\pm1}p_s\left[h_2(p_s)+p_{-s}\log_2(D^2-1)\right]\\
 &=h_2\!\left(\frac{1+1/D}{2}\right)
       +\frac{1-D^{-2}}2\log_2(D^2-1).
\end{aligned}
```

The input probe is locally prepared. A protocol starting from $`|\Phi_K\rangle`$ therefore produces a flagged state $`\sigma`$ with $`E_F(\sigma)\leq\log_2 K`$. The next estimate controls the difference between $`\sigma`$ and $`\omega`$ even when each block's dimension grows.

**Continuity estimate.** Set $`\epsilon=\tfrac12\|\sigma-\omega\|_1`$, $`\eta=\sqrt{2\epsilon-\epsilon^2}`$ and $`g(x)=(1+x)h_2(x/(1+x))`$. If Alice's target local dimension (including flags and references) is $`a`$, then

```math
E_F(\omega)\leq E_F(\sigma)+2\eta\log_2 a+g(\eta).
```

To see this, choose purifications with trace distance at most $`\eta`$, using Uhlmann's theorem and root fidelity at least $`1-\epsilon`$. Apply the same rank-one measurement on their purifying systems. Choose it to realize a minimizing pure ensemble of $`\sigma`$, using the purification ensemble theorem. It also realizes a pure ensemble of $`\omega`$. Trace out Bob and keep the measurement outcome $`X`$. On each resulting classical–quantum state, $`H(A|X)`$ equals the ensemble's average entropy of entanglement. Their trace distance is at most $`\eta`$. The finite-dimensional conditional entropy continuity bound gives the displayed error term, independent of the size of $`X`$. The minimum for $`\omega`$ is bounded by the ensemble just constructed. This proof uses no additivity assumption for arbitrary mixed states. [Winter, Lemma 2](https://arxiv.org/abs/1507.07775)

Here $`a=(2D^2)^B`$, since a lab retains $`B`$ sign bits and $`B`$ data–reference pairs. Any upper bound on channel error is also an upper bound on the trace distance used in the estimate. We obtain

```math
\log_2 K\geq B L(D)-2\eta B(1+2\log_2 D)-g(\eta).
```

For the middle partition, $`B=m`$, $`D=4^m`$ and $`n=m^2`$. Then $`B(1+2\log_2D)/n=1/m+4`$ stays bounded. Also $`L(D)=\log_2D+1+O(D^{-2}\log D)`$ as $`D\to\infty`$, by expansion of the displayed formula. The continuity correction per pair tends to zero for *every* sequence of errors tending to zero. The lower rate is $`\lim_{m\to\infty} L(4^m)/m=2`$, proving the middle entry.

For individual signs, $`B=n`$, $`D=4`$ and $`B(1+2\log_2D)/n=5`$. The locally prepared probe gives the benchmark

```math
R\geq L(4)=h_2(5/8)+\frac{15}{32}\log_2 15=2.785788969616458\ldots.
```

## Paying for entanglement in the test input

The measurement must work on entangled inputs too. Such an input can give a stronger converse when we subtract its initial entanglement. Set $`a=1/D`$, $`b=\sqrt{1-a^2}`$ in this calculation, and supply a copy of the pure probe

```math
\psi_t=\sqrt{1-t}\,u-\sqrt t\,w,
\qquad 0\leq t\leq1
```

for each independent block. Its entropy of entanglement is $`H_{\mathrm{in}}(t)=h_2(t)+t\log_2(D^2-1)`$ by the locally orthogonal Schmidt supports. On the span of $`u,w`$, the data swap sends $`u`$ to $`au+bw`$ and $`w`$ to $`bu-aw`$. Thus the same conditional vectors $`\chi_s`$ occur after the measurement, now with probabilities

```math
r_s=\frac{1+s\mu_t}{2},\qquad
\mu_t=a(1-2t)-2b\sqrt{t(1-t)}.
```

This follows by projecting $`\psi_t`$ onto the one-dimensional eigenspaces of the swap *within this two-dimensional span*. The mean entanglement produced per block before charging the input is

```math
H_{\mathrm{out}}(t)
=\sum_s r_s\big[h_2(p_s)+p_{-s}\log_2(D^2-1)\big]
=h_2(p_+)+\frac{1-a\mu_t}{2}\log_2(D^2-1).
```

For $`n`$ such pairs at fixed $`D`$, the initial pure input and Bell supply together have entropy of entanglement $`nH_{\mathrm{in}}(t)+\log_2 K`$. LOCC monotonicity bounds the entanglement of formation of the output by this amount. Both reference halves are assigned to their respective local labs in this cut, and the simulator acts as the identity on the references. The ideal flagged state has entanglement of formation $`nH_{\mathrm{out}}(t)`$; the preceding continuity estimate differs by $`o(n)`$ at vanishing error. Subtracting the charged input yields

```math
R\geq h_2(p_+)-h_2(t)
+\left[b^2\left(\tfrac12-t\right)+ab\sqrt{t(1-t)}\right]\log_2(D^2-1).
```

At $`t=0`$ this recovers $`L(D)`$. For every fixed $`D\geq2`$ the gain of order $`\sqrt t`$ has positive coefficient, while the entropy charge is $`O(t\log(1/t))`$ and the other change is $`O(t)`$. Sufficiently small positive $`t`$ strictly improves the bound. At $`D=4`$, the explicit choice $`t=1/1024`$ gives $`R\geq 2.8005772155435886\ldots`$. This proves the lower bound in the table without requiring an optimization over test states.

The remaining gap to the upper bound of three ebits concerns the fixed local dimension. Using the large-$`D`$ expansion to replace $`L(4)`$ by $`\log_2 4+1`$ would discard a finite term on *every* pair. Likewise, the fixed-$`B`$ frontier cannot simply be substituted with $`B=m`$ in the middle limit. The binomial upper bound and the dimension-dependent continuity estimate above supply the required uniform control for that limit.
