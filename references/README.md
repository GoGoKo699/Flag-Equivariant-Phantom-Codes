# Related work and source attribution

The central distinction is between code-space symmetry and a permutation of the individual sparse check rows in a binary CSS stabilizer code.

| Work | Established ingredient or result | Relationship to this construction |
|---|---|---|
| [Koh et al. (2026)](https://arxiv.org/abs/2601.20927), *Entangling logical qubits without physical operations* | Phantom codes realize in-block logical entangling operations by physical qubit relabelling. | We adopt the operational objective, not the finite searches or noise simulations. |
| [Morris and Malz (2026)](https://arxiv.org/abs/2604.15111), *Constraints on phantom codes from automorphism group bounds* | General logarithmic ceiling on the encoded dimension for binary phantom codes of distance at least two, with a stated exception. | Our low-rate family obeys it. |
| [Mao, Sun and Zhang (2026)](https://arxiv.org/abs/2609.16542v1), *Phantom Codes: Hardness, Rate Optimal qLDPC Constructions, and Distance Limits* | Theorems 1.2–1.3, Lemma 5.7 and Problem 6.2: bounded-degree and bounded-weight fixed-distance codes at logarithmic dimension; CSS lower bound when distance exceeds a uniform check-weight bound. | The explicitly sparse commuting-stabilizer family attains the leading permitted quadratic exponent in the length, with exponentially growing distance. |
| [Tillich and Zémor (2014)](https://doi.org/10.1109/TIT.2013.2292061), *Quantum LDPC codes with positive rate and minimum distance proportional to the square root of the blocklength* | Hypergraph-product construction and distance theory ([preprint](https://arxiv.org/abs/0903.0566v2)). | Established ingredients; direct quotient proof here for the full-row-rank repetition factor. |
| [He et al. (2026)](https://arxiv.org/abs/2607.12948v1), *Logical Entangling with Phantom Codes in Hypergraph Products*, Theorem 2 | Simplex–repetition classification allowing repeated/zero coordinates and other equivalences. Canonical all-line-triple simplex checks have growing column weight. | Our repeated simplex is within the classification. The new ingredient is a fully equivariant sparse presentation preserving literal check-row and column permutations. |
| [Matsuura et al. (2026)](https://arxiv.org/abs/2609.37699v1), *Constant-rate quantum codes with low-weight stabilizers and full logical Clifford actions via transversal and fold-transversal gates* | Full flag chambers, panel incidence and HGP; all-panel parity gives the Steinberg module in PRISM. Full Clifford generation uses additional operations including inter-block CNOT. | We credit the chamber/panel/HGP route. Mixed equality/parity and type copies yield the natural repeated-simplex kernel with a single-block full CNOT permutation image, not better rate or full Clifford group. |
| [Malcolm et al. (2026)](https://doi.org/10.1038/s41467-026-73061-9), *Computing efficiently in QLDPC codes* ([preprint](https://arxiv.org/abs/2502.07150)) | SHYPS combines subsystem hypergraph products with low-weight gauge operators and logical Clifford functionality. | Gauge operators need not commute; the group actions and gate models differ from full single-block CNOT permutation action on a CSS stabilizer code. |

## Educational source

**Breuckmann and Eberhardt**, [Quantum Low-Density Parity-Check Codes](https://doi.org/10.1103/PRXQuantum.2.040101), PRX Quantum 2, 040101 (2021), [arXiv:2103.06309v2](https://arxiv.org/abs/2103.06309v2). This one educational anchor covers stabilizer/CSS codes, LDPC parameters, Tanner graphs, homology and HGP. See the [bridge](../learning/QLDPC_BRIDGE.md).

## Evidence boundary

The comparisons distinguish stated models and are not exhaustive priority certification. The [scientific account](../science/README.md) proves the specific flag construction, distance and GL action; the asymptotic converse is invoked with its hypotheses and attributed, not reproved. The finite checks do not demonstrate decoder thresholds or hardware advantage.
