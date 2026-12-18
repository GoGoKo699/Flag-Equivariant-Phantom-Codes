# Hypergraph product: commuting checks and exact distance

[Classical seed](02_flag_seed.md) · [Next: logical action](04_logical_action.md)

Let $`H\in\mathbb F_2^{r\times m}`$ be the preceding flag parity matrix. The argument below needs only that $`\dim\ker H=k`$ and that its classical minimum distance is $`D`$. In particular, it does not assume that the rows of $`H`$ are independent.

Let $`Q\in\mathbb F_2^{(L-1)\times L}`$ have a one in positions $`j,j+1`$ of row $`j`$ and zeros elsewhere. This is the parity-check matrix of the length-$`L`$ repetition code. It has full row rank. Its kernel is spanned by the length-$`L`$ all-ones vector $`\mathbf 1_L`$, and its row space is the subspace of even-parity vectors.

## Quantum code and incidence

Use the CSS hypergraph-product construction of [Tillich and Zémor](https://doi.org/10.1109/TIT.2013.2292061):

```math
\begin{aligned}
H_X&=[H\otimes I_L\mid I_r\otimes Q^T],\\
H_Z&=[I_m\otimes Q\mid H^T\otimes I_{L-1}].
\end{aligned}
```

The two sectors of qubit labels are

- $`(j,t)`$, where $`j`$ is a seed coordinate and $`1\leq t\leq L`$;
- $`(a,t)`$, where $`a`$ is a seed check and $`1\leq t\leq L-1`$.

Thus there are $`N=mL+r(L-1)`$ physical qubits. Orthogonality follows from

```math
H_XH_Z^T=H\otimes Q^T+H\otimes Q^T=0.
```

The listed X checks have weight at most $`3+2=5`$, and Z checks at most $`2+4=6`$. A first-sector qubit has total incidence at most $`4+2=6`$; a second-sector qubit at most $`2+3=5`$. These bounds count the redundant seed checks.

We now prove the dimension and both logical distances directly. Write a binary Pauli-support vector as $`(A,B)`$ with $`A\in\mathbb F_2^{m\times L}`$ and $`B\in\mathbb F_2^{r\times(L-1)}`$. Its weight is the sum of the two binary Hamming weights, denoted $`\mathrm{wt}(A,B)`$.

## Z logical classes and their minimum weight

A Z Pauli commutes with the X stabilizers exactly when

```math
HA+BQ=0.
```

Define the parity projection $`s=A\mathbf 1_L`$. Multiplication of the cycle equation by $`\mathbf 1_L`$ gives $`Hs=0`$. Adding any Z stabilizer changes the support by

```math
(A,B)\longmapsto(A+CQ,B+HC),
```

for some $`C\in\mathbb F_2^{m\times(L-1)}`$. The parity projection is unchanged because $`Q\mathbf 1_L=0`$.

Conversely, suppose a Z cycle has $`s=0`$. Every row of $`A`$ has even parity, so $`A=CQ`$ for a unique $`C`$ by full row rank of $`Q`$. Substituting into the cycle equation gives

```math
(HC+B)Q=0.
```

Since $`Q`$ has full row rank, $`B=HC`$. The support is then exactly that of a Z stabilizer. Finally, every $`s\in\ker H`$ is represented by $`(s e_t^T,0)`$, where $`e_t`$ is any standard coordinate vector of length $`L`$.

The logical Z space is therefore isomorphic to $`\ker H`$, so it has dimension $`k`$. A nontrivial logical class has

```math
\mathrm{wt}(A,B)\geq\mathrm{wt}(s)\geq D.
```

For a weight-$`D`$ vector $`s\in\ker H`$, the representative $`(s e_t^T,0)`$ has weight exactly $`D`$. The Z distance is $`d_Z=D`$.

## X logical classes and their minimum weight

An X Pauli is a cycle exactly when

```math
AQ^T+H^TB=0.
```

Column $`t`$ of the first term is $`A_t+A_{t+1}`$, where $`A_t`$ denotes column $`t`$ of $`A`$. Thus all columns of $`A`$ have a common class in $`\mathbb F_2^m/\mathrm{im}(H^T)`$. Adding any X stabilizer changes the support by

```math
(A,B)\longmapsto(A+H^TY,B+YQ^T)
```

for some $`Y\in\mathbb F_2^{r\times L}`$, leaving that class unchanged.

Suppose the common class is zero. Choose a matrix $`Y`$ such that $`A=H^TY`$, and add the corresponding X stabilizer. This reduces the support to $`(0,B')`$, where $`H^TB'=0`$. All columns of $`B'`$ lie in $`\ker H^T`$. Define columns of $`E\in\mathbb F_2^{r\times L}`$ by

```math
E_1=0,\qquad E_{t+1}=E_t+B'_t.
```

Then $`H^TE=0`$ and $`EQ^T=B'`$. Adding the X stabilizer with coefficient matrix $`E`$ removes the remaining support. Hence a cycle with zero common class is trivial.

Every common class $`[a]`$ is represented by $`(a\mathbf 1_L^T,0)`$, and the quotient has dimension $`m-\mathrm{rank}(H)=k`$. For a nontrivial class each of the $`L`$ columns of $`A`$ must be nonzero, so its representative has weight at least $`L`$. Some standard basis vector $`e_j`$ lies outside $`\mathrm{im}(H^T)`$ because that image is a proper subspace. The representative $`(e_j\mathbf 1_L^T,0)`$ has weight $`L`$, establishing $`d_X=L`$.

## CSS parameters

The X and Z logical quotients have dimension $`k`$, so the stabilizer code encodes $`k`$ qubits. The full Pauli distance is

```math
d=\min(d_X,d_Z)=\min(L,D).
```

A mixed X/Z Pauli that is a nontrivial logical operator has at least one nontrivial sector, and its support contains that sector's support. Hence mixed operators cannot lower this minimum. The proof applies to the redundant-check seed without any assumption of full row rank for $`H`$.
