# Flag-Equivariant Phantom Codes

**Can a quantum LDPC stabilizer code have growing distance and realize every in-block logical CNOT circuit by permuting physical qubits?** Yes, at the asymptotically sharp length scale for bounded-weight CSS phantom codes.

For every integer $`k\ge 3`$, an explicit sparse classical code on complete binary flags, combined with a repetition code by the hypergraph product, gives a CSS stabilizer code encoding $`k`$ logical qubits. Every logical linear reversible transformation is induced by a physical-qubit permutation. The chosen stabilizer checks have weight at most six, and each physical qubit belongs to at most six chosen checks in total.

Taking the repetition length $`L=2^k`$ gives distance and physical block length

```math
d=2^k,\qquad \log_2 N=\frac{k^2}{2}+\frac{3k}{2}+O(\log k).
```

This attains the leading quadratic coefficient of the CSS length lower bound of [Mao, Sun and Zhang (2026), Lemma 5.7 and Problem 6.2](https://arxiv.org/abs/2609.16542v1), with growing distance and constant check weight and degree. The construction is consistent with the [simplex–repetition classification](https://arxiv.org/abs/2607.12948v1). Its new ingredient is a bounded-degree Tanner presentation of a replicated simplex code, whose check rows and coordinates are permuted together by the full linear group.

## Construction and parameters

Let $`M=\prod_{j=1}^k (2^j-1)`$ count complete flags. The seed has length $`m=(k-1)M`$ and $`r=(2k-4)M+M/3`$ possibly redundant rows. Copies at each flag are tied by equality checks. Panels changing the first flag subspace impose three-term linearity; other panels impose equality. The kernel is a replicated binary simplex code.

The hypergraph product with path repetition of length $`L\ge2`$ has exact parameters

```math
N=mL+r(L-1),\qquad d=\min\!\left\{\frac{m\,2^{k-1}}{2^k-1},L\right\}.
```

| Logical qubits | Repetition length | Physical qubits | Distance |
|---:|---:|---:|---:|
| 3 | 8 | 679 | 8 |
| 4 | 16 | 35,595 | 16 |

Choosing repetition length equal to the seed distance instead yields square-root growth of distance in physical length at a larger quadratic exponent for block length. These are distinct regimes, not simultaneous guarantees at the shortest length scale.

Given a logical CNOT circuit, multiply its binary transvection matrices to obtain one invertible matrix. Apply that matrix to each flag, carrying the corresponding sparse check labels and leaving the repetition coordinates unchanged. The resulting permutation of both quantum coordinate blocks implements the desired logical circuit. No additional quantum operation is needed in the ideal relabelling model. Physical movement or swaps, if required by an architecture, still have a cost.

## Read the science

| To inspect | Read |
|---|---|
| Model, theorem and proof route | [Scientific account](science/README.md) |
| Flag seed, kernel and sparse checks | [Flag construction](science/02_flag_seed.md) |
| CSS product, exact distance and degree | [Hypergraph product](science/03_hypergraph_product.md) |
| Full logical CNOT action and phases | [Logical action](science/04_logical_action.md) |
| Converse comparison and parameter frontier | [Parameter frontier](science/05_parameter_frontier.md) |
| Scientific attribution and limitations | [Prior work and limits](science/06_prior_work_and_limits.md), [references](references/README.md), [bibliography](references/bibliography.bib) |
| Exact finite checks and their scope | [Verification](verification/README.md) |

## Learn the project

The single educational anchor is **Nikolas P. Breuckmann and Jens Niklas Eberhardt, Quantum Low-Density Parity-Check Codes (2021)**, [PRX Quantum 2, 040101](https://doi.org/10.1103/PRXQuantum.2.040101). The [qLDPC bridge](learning/QLDPC_BRIDGE.md) identifies relevant sections and translates their notation into the flag-code setting.

The [30-milestone map](learning/MILESTONES.md) has 12 preliminary and 18 innovation milestones, each with a central question, understanding target, dependencies, conceptual connection and references. Use the bridge alongside the map; the [LLM reading guide](llms.txt) connects questions to authoritative files.

## Reproduce the finite checks

From the repository root, using Python 3 and no third-party packages:

```bash
python3 verification/run_all.py
```

The checks reproduce the classical seeds at three and four logical dimensions; for the 679-qubit product they test commutation, stabilizer ranks, chosen check weights/degrees and all 168 invertible logical linear transformations on logical Pauli representatives. Exact distance and the asymptotic result follow from proof, not exhaustive enumeration of quantum errors.

## Scope

This constructive asymptotic result concerns commuting binary CSS stabilizers with explicitly counted, possibly redundant checks. Full in-block CNOT permutation action is not full Clifford functionality or universal computation. No geometrical locality, circuit-level threshold, decoder runtime, efficient physical permutation hardware, or practical advantage over other codes is established. Physical block length grows exponentially in a quadratic function of the encoded dimension; the result principally concerns attainability of the theoretical frontier.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
