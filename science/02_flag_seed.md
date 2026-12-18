# The flag-equivariant classical seed

[Theorem](README.md) · [Next: quantum product](03_hypergraph_product.md)

The standard binary simplex code is highly symmetric, but the full collection of its additive parity checks has growing coordinate incidence. We retain its natural linear action by spreading the constraints over complete flags and by distinguishing the position of a subspace within a flag. This realizes the same logical information in a sparse, genuinely equivariant Tanner presentation.

## Flags and panels

Set $`V=\mathbb F_2^k`$. A complete flag is a chain

```math
0=V_0\subset V_1\subset\cdots\subset V_{k-1}\subset V_k=V,
\qquad \dim V_i=i.
```

Let $`\mathcal F`$ be the set of complete flags. Each first line is spanned by a unique nonzero binary vector. Choosing this line, then a complete flag of the quotient by it, gives

```math
M=|\mathcal F|=(2^k-1)(2^{k-1}-1)\cdots(2-1).
```

For $`1\leq i\leq k-1`$, a panel of type $`i`$ fixes the entire flag except its $`i`$-dimensional subspace. It contains precisely three flags: the possible $`V_i`$ correspond to lines of the two-dimensional quotient $`V_{i+1}/V_{i-1}`$. Every flag belongs to exactly one panel of each type. Consequently each type has $`M/3`$ panels.

## Coordinates and parity checks

A classical bit is indexed by a pair $`(F,i)`$, where $`F\in\mathcal F`$ and $`i\in\{1,\ldots,k-1\}`$. Write its value as $`x_{F,i}`$. Introduce the following checks:

| Check | Support | Number of checks |
|---|---|---:|
| Adjacent copies | $`x_{F,i}+x_{F,i+1}=0`$ for each flag and $`1\leq i\leq k-2`$ | $`(k-2)M`$ |
| Type 1 panel | $`x_{F,1}+x_{F',1}+x_{F'',1}=0`$ for its three flags | $`M/3`$ |
| Type $`i\geq2`$ panel | All three pairwise equalities among its three bits at type $`i`$ | $`(k-2)M`$ |

Denote the resulting binary parity-check matrix by $`H`$. Its size is $`r\times m`$, where

```math
m=(k-1)M,\qquad r=(2k-4)M+M/3.
```

Rows have weight two or three. A coordinate occurs in at most two adjacent-copy checks and at most two panel equalities (or in one type 1 panel check). The row weight is at most three and the column weight at most four. Dependent checks are retained: in particular all three equalities in each panel are used so that permutations of its three flags permute check labels.

## Kernel: exactly the repeated simplex code

**Proposition.** The words in $`\ker H`$ are precisely

```math
x_{F,i}=a^T v(F),\qquad a\in V,
```

where $`v(F)`$ is the unique nonzero vector spanning $`V_1`$ of $`F`$.

**Proof.** The adjacent-copy checks make the value independent of $`i`$. Call it $`x_F`$. Equalities on panels of types $`i\geq2`$ make $`x_F`$ constant when a flag is changed at any position other than the first.

To prove that these equalities connect all flags with a fixed first line, work in the quotient by that line. Complete flags in any finite-dimensional binary vector space are connected by single-position changes. Indeed, to introduce a desired first line $`U`$ into a current flag $`(W_1,\ldots,W_s)`$, find the smallest $`j`$ for which $`U\subset W_j`$. If $`j>1`$, replace $`W_{j-1}`$ by $`W_{j-2}+U`$. The replacement is permitted because its dimension is $`j-1`$, it contains $`W_{j-2}`$, and it lies in $`W_j`$. Repeating this operation moves $`U`$ down until it is the first line. The remaining positions can be aligned inductively in the quotient by $`U`$. This proves the connectivity claim.

It follows that $`x_F=f(v(F))`$ for some function on the nonzero vectors. Every two-dimensional subspace extends to a flag. Its type 1 panel has first vectors $`u`$, $`v`$, and $`u+v`$, for distinct nonzero $`u,v`$. The panel check therefore implies

```math
f(u)+f(v)+f(u+v)=0.
```

Set $`f(0)=0`$. This establishes additivity for all pairs, including equal arguments and zero. Hence $`f`$ is linear, with the unique representation $`f(v)=a^Tv`$ for some $`a\in V`$. Conversely, such functions satisfy all the checks. This proves the proposition.

There are exactly $`2^k`$ codewords. Uniform multiplicity of the first line follows by counting quotient flags, and every nonzero binary linear form is one on exactly $`2^{k-1}`$ vectors. Thus every nonzero codeword has weight

```math
D=(k-1)M\frac{2^{k-1}}{2^k-1}.
```

In particular the seed has exact parameters $`[m,k,D]`$.

## Equivariance of the Tanner graph

For any $`g\in\mathrm{GL}(k,2)`$, send $`(F,i)`$ to $`(gF,i)`$, where $`gF`$ is obtained by applying $`g`$ to every subspace in the flag. Adjacent-copy checks, type 1 panels and panel-equality edges are all mapped within their own check families. This gives a coordinate permutation **and** a check-label permutation, not merely preservation of the parity-check row span.

On the kernel, the moved word is

```math
(gx_a)_{F,i}=(x_a)_{g^{-1}F,i}
=a^Tg^{-1}v(F)
=(g^{-T}a)^Tv(F).
```

Consequently the classical seed realizes the full contragredient linear action on its $`k`$-dimensional kernel. This Tanner-graph equivariance is what permits the same physical permutations to lift to the quantum product.
