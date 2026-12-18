# Logical CNOTs by coordinate permutations

[Quantum product](03_hypergraph_product.md) · [Next: parameter frontier](05_parameter_frontier.md)

The code's permutation property comes from equivariance of the entire seed Tanner graph rather than just of its code space.

## Lift to physical qubits

For $`g\in\mathrm{GL}(k,2)`$, let $`P_g`$ be the permutation matrix acting on seed coordinates $`(F,i)`$ and $`S_g`$ the permutation matrix acting on seed check labels. By the seed construction,

```math
HP_g=S_gH.
```

On the two quantum qubit sectors define the physical permutation by its action on Pauli-support matrices:

```math
(A,B)\longmapsto(P_g A,S_g B).
```

It preserves the CSS cycle equations because

```math
\begin{aligned}
H(P_gA)+(S_gB)Q&=S_g(HA+BQ),\\
(P_gA)Q^T+H^T(S_gB)&=P_g(AQ^T+H^TB).
\end{aligned}
```

The second identity uses $`H^TS_g=P_gH^T`$, which follows from the first permutation identity and orthogonality of permutation matrices. It also preserves the stabilizer spans. For example a Z stabilizer $`(CQ,HC)`$ is sent to $`((P_gC)Q,H(P_gC))`$; the X stabilizer with coefficient matrix $`Y`$ is sent to the one with coefficient matrix $`S_gY`$.

Thus the physical-coordinate permutation preserves the codespace: every positive pure-X or pure-Z stabilizer generator is mapped to a positive stabilizer of the same type.

## Induced logical operation

The parity projection for Z classes transforms as

```math
(P_gA)\mathbf1_L=P_g(A\mathbf1_L).
```

The classical seed identified $`\ker H`$ with $`V=\mathbb F_2^k`$ through $`a\mapsto x_a`$, and $`P_g`$ acts on $`a`$ as $`g^{-T}`$. Therefore, in this chosen Z logical basis,

```math
[Z]\longmapsto g^{-T}[Z].
```

The logical X and Z spaces have a nondegenerate pairing from Pauli commutation. In the dual X logical basis, invariance of this pairing forces

```math
[X]\longmapsto g[X].
```

No hidden logical Pauli correction is needed. Physical-coordinate permutations conjugate tensor products of pure X or pure Z operators to positive pure operators of the same type. Choose positive pure-X and pure-Z representative logical generators with the prescribed pairings. Equal classes of positive pure operators differ by a positive stabilizer, so the displayed action fixes the signs as well as the binary classes.

Equivalently, let $`U_g`$ send a logical computational basis state $`|z\rangle`$ to $`|gz\rangle`$. Its conjugation action on the logical Pauli generators is precisely the two signed actions above. The encoded physical permutation and $`U_g`$ therefore differ only by a global phase, since the logical Pauli generators generate the full logical matrix algebra.

## Explicit implementation rule

A CNOT from control $`j`$ to target $`i`$ adds bit $`j`$ to bit $`i`$ of a binary computational-basis label. Its matrix is

```math
g=I_k+e_i e_j^T,\qquad i\neq j.
```

Apply $`g`$ to every subspace of every flag label. Leave its type index unchanged; transport a check by applying $`g`$ to every flag in its support. Leave the repetition-path index unchanged in both qubit sectors. This specifies the physical permutation for that logical CNOT.

Every invertible binary matrix factors into elementary row additions, with row exchanges realized by three additions. Hence the same rule realizes every CNOT circuit. Alternatively, multiply its elementary matrices first and apply the resulting permutation once. For a circuit of $`T`$ CNOTs, forming the matrix costs $`O(Tk)`$ binary entry operations by row additions. Canonically storing each flag's subspaces by reduced binary bases makes the transformation of each label polynomial in $`k`$. Enumerating all $`N`$ labels and matching their transformed labels by sorting gives explicit permutation indices in $`N\,\mathrm{poly}(k+\log L)`$ classical bit operations. Listing the permutation uses $`O(N\log N)`$ bits; it need not be materialized in a symbolic relabeling model.

The constructive resource is a deterministic permutation of $`N`$ named physical coordinates: no additional encoded block, ancilla qubit, measurement, conditional success event or nontrivial one-qubit gate is needed for the ideal logical transformation. The calculation does not assert that transporting physical qubits is free. In a relabeling model the logical permutation is a classical label update; a fixed hardware layout may impose routing and syndrome-extraction costs.
