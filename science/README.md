# A bounded-weight phantom code with increasing distance

[Repository index](../README.md) · [Construction](02_flag_seed.md) · [Parameter frontier](05_parameter_frontier.md)

A phantom stabilizer code implements every in-block logical CNOT circuit by a permutation of its physical qubits. The question here is whether such a code can have simultaneously growing logical dimension and distance while keeping stabilizer checks sparse.

All vector spaces, matrices and scalar products below are over the binary field $`\mathbb F_2`$. We use CSS stabilizer codes with positive stabilizer signs. A chosen stabilizer presentation may include dependent checks; **every listed check is counted** in the weight and qubit-incidence bounds.

## Theorem

For every integer $`k\geq 3`$ and path length $`L\geq 2`$, there is an explicit binary CSS stabilizer code with parameters

```math
\begin{aligned}
M&=\prod_{j=1}^{k}(2^j-1),\\
m&=(k-1)M,\\
r&=(2k-4)M+M/3,\\
D&=\frac{2^{k-1}}{2^k-1}m,\\
N&=mL+r(L-1),\\
d&=\min(D,L).
\end{aligned}
```

The code encodes exactly $`k`$ logical qubits, and:

- Its listed stabilizer generators have weight at most six.
- Each physical qubit occurs in at most six listed generators in total, counting both X and Z types.
- For a suitable logical basis, every matrix $`g\in\mathrm{GL}(k,2)`$ is realized by a physical-coordinate permutation. On logical X Paulis this acts as $`g`$, and on logical Z Paulis as $`g^{-T}`$. Thus every logical CNOT circuit is realized up to a global phase.

In particular, the choice $`L=2^k`$ gives $`[[N,k,2^k]]`$ codes with

```math
\log_2 N=\frac{k^2}{2}+\frac{3k}{2}+O(\log k).
```

The leading coefficient of $`k^2`$ agrees with the bounded-weight CSS converse in Lemma 5.7 of [Mao, Sun and Zhang](https://arxiv.org/abs/2609.16542v1), which requires $`\log_2 N\geq k(k-1)/2-O_W(k)`$ when the check weight is bounded by $`W`$ and $`d>W`$. The construction makes the scale in their Problem 6.2 attainable, even with increasing distance.

## How the proof is organized

1. [A flag-equivariant classical seed](02_flag_seed.md): a bounded-degree Tanner presentation of a repeated simplex code of dimension $`k`$ and distance $`D`$.
2. [The quantum hypergraph product and exact distance](03_hypergraph_product.md): tensor the seed with a path-repetition check matrix to obtain a commuting stabilizer family.
3. [Logical automorphism action](04_logical_action.md): show that each linear transformation permutes both coordinate and check labels and induces the required logical action with no Pauli-sign ambiguity.
4. [Parameter frontier](05_parameter_frontier.md): compare the construction to the known converse and state its finite and asymptotic costs.
5. [Prior work and limits](06_prior_work_and_limits.md): distinguish the contributions of existing constructions and the present result.

The theorem is an existence and explicit-construction result for a stabilizer code in the coordinate-permutation model. It is not a hardware noise threshold, a low-routing-cost implementation, or a constant-rate coding result.
