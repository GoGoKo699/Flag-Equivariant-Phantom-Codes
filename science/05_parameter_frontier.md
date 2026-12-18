# Distance and block-length frontier

[Logical action](04_logical_action.md) · [Next: context and limitations](06_prior_work_and_limits.md)

## Matching the leading term of a published converse

The flag count admits a simple asymptotic identity:

```math
\begin{aligned}
M&=2^{k(k+1)/2}\prod_{j=1}^{k}(1-2^{-j}),\\
\log_2 M&=\frac{k(k+1)}2+O(1).
\end{aligned}
```

The product converges to a strictly positive constant, since the series of $`2^{-j}`$ converges. The seed length $`m=(k-1)M`$ and check count $`r=(2k-4)M+M/3`$ are both of order $`kM`$; the seed distance $`D/m=2^{k-1}/(2^k-1)`$ tends to $`1/2`$.

For $`L=2^k`$, we have $`L\leq D`$ when $`k\geq3`$. Indeed,

```math
D=(k-1)2^{k-1}\prod_{j=1}^{k-1}(2^j-1),
```

and the coefficient multiplying $`2^{k-1}`$ is at least six. Thus the quantum distance is exactly $`d=2^k`$, and

```math
\begin{aligned}
N&=m2^k+r(2^k-1)=\Theta(kM2^k),\\
\log_2 N&=\frac{k(k+1)}2+k+\log_2 k+O(1).
\end{aligned}
```

In their quantitative CSS distance obstruction, Mao, Sun and Zhang ([arXiv:2609.16542v1](https://arxiv.org/abs/2609.16542v1), Lemma 5.7, Eq. (3)) show that for a phantom CSS code with bounded generator weight $`W`$ and distance $`d>W`$,

```math
(1+2W!W^W)N\geq
2^{k(k-1)/2-C_W k},
```

where $`C_W`$ is a constant depending on $`W`$. Their Problem 6.2 asks whether the implied quadratic-exponent block-length scale is attainable below the distance no-go threshold.

Taking $`W=6`$, our explicit family has $`d=2^k>6`$ and

```math
\log_2 N=\frac{k^2}{2}+O(k).
```

The lower bound has the same leading coefficient. This proves leading-order attainability; neither the linear term of the optimal block length nor finite-size optimality follows. In particular, the family does not have constant rate.

## Adjustable distance

For any integer $`2\leq L\leq D`$, the same construction has distance $`d=L`$ and $`N=mL+r(L-1)`$. Uniformly over this interval, $`N=\Theta(mL)`$. Therefore

```math
\log_2 N=\frac{k(k+1)}2+\log_2 L+\log_2 k+O(1).
```

Taking $`L=D`$ gives another useful endpoint:

```math
d=\Theta(\sqrt N),\qquad
\log_2 N=k(k+1)+2\log_2 k+O(1).
```

At this endpoint the distance is of square-root order in block length, with the same constant bounds on check weight and degree, but at a larger block-length scale for each fixed logical dimension. This is a construction tradeoff within the family, not a proof of an optimal distance-length tradeoff over all phantom codes.

## Concrete instances

The exact formulas yield:

| Logical qubits | Path length | Physical qubits | Distance |
|---:|---:|---:|---:|
| 3 | 8 | 679 | 8 |
| 3 | 24 | 2,135 | 24 |
| 4 | 16 | 35,595 | 16 |
| 4 | 504 | 1,162,875 | 504 |

The flag-seed data for these instances are $`(m,r,D)=(42,49,24)`$ for $`k=3`$ and $`(945,1365,504)`$ for $`k=4`$.

The distance column is proved by the quotient argument, not inferred from finite sampling. For example, the first instance has binary check-matrix ranks $`382`$ and $`294`$, respectively, which sum to $`679-3`$. Direct enumeration of the classical flags at $`k=3,4`$ also verifies the row/column bounds, the seed rank and the weights of all seed codewords.

## Resource interpretation

The code stores $`k`$ logical qubits in $`N`$ physical qubits. The low-density assertion is about the chosen stabilizer generators, including redundant ones. All $`N`$ qubits and all listed check incidences are counted. Being permutation-only does not imply a geometrically local implementation or a low physical error rate.

The distinguishing combination is **full in-block CNOT addressability, bounded stabilizer weight and qubit degree, and growing distance at the sharp leading block-length exponent**. These are algebraic guarantees rather than a measured hardware performance claim.
