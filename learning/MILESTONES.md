# Project understanding map: 30 milestones

This project-defined map contains exactly **30 milestones** and is common to every reader. Its contents do not depend on an individual's knowledge or progress.

The **12 background/preliminaries milestones** join finite-dimensional binary linear algebra, classical coding, stabilizers and hypergraph products. The **18 narrative/innovation milestones** develop the geometric seed, its two quantum quotients and logical action, and the consequences for the length–distance trade-off. The narrative requires more room because these separate mechanisms must then fit together.

The single educational anchor is Nikolas P. Breuckmann and Jens Niklas Eberhardt's *Quantum Low-Density Parity-Check Codes* (2021). See the [source bridge](QLDPC_BRIDGE.md) for the verified version and section mapping. The linked scientific pages remain authoritative for the exact statements and proofs.

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | M01–M03 | Binary vectors, classical codes and check presentations |
| Background/preliminaries | M04–M06 | Flags, linear symmetries and simplex words |
| Background/preliminaries | M07–M09 | CSS codes, logical classes and resource accounting |
| Background/preliminaries | M10–M12 | Repetition, products and the complete target |
| Narrative/innovation | M13–M20 | Mixed panels and the exact equivariant seed |
| Narrative/innovation | M21–M25 | Quantum product, bounded incidence and exact logical distances |
| Narrative/innovation | M26–M27 | Physical permutations realizing the logical CNOT group |
| Narrative/innovation | M28–M30 | Length–distance frontier, comparison and synthesis |


## Phase I: background/preliminaries

### M01 Binary vector spaces

**Central question.** What does linear algebra over the two-element field mean?

**Understanding target.** Interpret binary vectors, addition modulo two, rank, and binary dot products. Distinguish a subspace dimension from the number of vectors it contains.

**Prerequisites.** None.

**Conceptual connection.** The same binary parity operation describes both classical constraints and Pauli commutation.

**Canonical sources.** [Anchor §I.A](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/README.md).

### M02 Classical parity checks and distance

**Central question.** How can a rectangular binary matrix define a code?

**Understanding target.** Interpret the kernel of H as the code; rank-nullity determines dimension and the minimum Hamming weight of a nonzero kernel vector determines distance.

**Prerequisites.** M01.

**Conceptual connection.** Sparse individual checks do not establish global distance: the entire kernel matters.

**Canonical sources.** [Anchor §I.A; II.B.2](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/02_flag_seed.md).

### M03 Tanner graphs and redundant checks

**Central question.** Why distinguish a matrix presentation from its code?

**Understanding target.** Translate rows and columns into check and variable vertices. Row weight is check size; column weight is the number of listed checks involving a variable. Redundant rows can preserve the kernel while changing the presentation.

**Prerequisites.** M02.

**Conceptual connection.** Keeping redundant rows can preserve the full symmetry of a check list, but those rows must still be counted.

**Canonical sources.** [Anchor §II.B.2](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/02_flag_seed.md).

### M04 Lines planes and complete flags

**Central question.** What is a complete flag over the binary field?

**Understanding target.** In $`V=\mathbb F_2^k`$, distinguish lines, planes, and chains of nested subspaces of dimensions one through k−1. Every nonzero vector specifies one line; a two-dimensional plane contains three nonzero vectors.

**Prerequisites.** M01.

**Conceptual connection.** Flags carry the space's linear symmetry and can mediate constraints without growing their weight.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M05 Invertible maps and transvections

**Central question.** What does a change of coordinates do to a complete flag?

**Understanding target.** Interpret $`g\in GL(k,2)`$ as an invertible binary matrix acting on vectors and subspaces. Binary Gaussian elimination explains why elementary coordinate additions generate this group.

**Prerequisites.** M01, M04.

**Conceptual connection.** Each transvection acts like a CNOT on computational-basis labels; the group acts globally on nested subspaces.

**Canonical sources.** [scientific account](../science/04_logical_action.md).

### M06 Linear function evaluation words

**Central question.** Why are nonzero linear functions natural codewords?

**Understanding target.** For a vector a, interpret $`f_a(v)=a^Tv`$. For nonzero a this evaluates to one on half the vectors. Uniformly repeating each value scales the length and weight but not the dimension.

**Prerequisites.** M01, M02, M04.

**Conceptual connection.** The desired seed word space is a repeated binary simplex code, distinct from the chosen sparse presentation.

**Canonical sources.** [scientific account](../science/02_flag_seed.md); [related work](../references/README.md).

### M07 CSS commutation

**Central question.** When do binary conditions become valid quantum stabilizer checks?

**Understanding target.** Associate each binary row with a pure X or Z Pauli string. Two unlike types commute if their support overlap has even parity, so $`H_{X} H_{Z}^T=0`$ is required.

**Prerequisites.** M01, M02.

**Conceptual connection.** A product construction must guarantee the same commutation identity for all listed checks, not merely individually.

**Canonical sources.** [Anchor §II.A.1](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M08 Logical operators as quotients

**Central question.** Why is an undetected error not automatically a nontrivial logical operator?

**Understanding target.** Read Z logical classes as $`\ker H_X/\mathrm{im}\, H_Z^T`$ and X logical classes as $`\ker H_Z/\mathrm{im}\, H_X^T`$. Distinguish commuting strings, stabilizer products, encoded dimension, and minimum nontrivial weight.

**Prerequisites.** M01, M02, M07.

**Conceptual connection.** The quantum distance proof must remove stabilizers before counting the weight of a logical class.

**Canonical sources.** [Anchor §II.A.1; II.B.1](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M09 Sparsity and resources

**Central question.** What distinguishes qLDPC from a family with merely small checks?

**Understanding target.** Distinguish N, k, distance, check weight, and total per-qubit incidence over both X and Z checks. Count all listed checks, including dependent ones.

**Prerequisites.** M03, M07, M08.

**Conceptual connection.** Sparse Tanner incidence does not bound geometrical SWAP overhead or establish a fault-tolerance threshold.

**Canonical sources.** [Anchor §II.A.2; VI](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/README.md).

### M10 The path repetition code

**Central question.** Why can a path set a tunable distance at bounded incidence?

**Understanding target.** The length-L path matrix Q has weight-two checks on adjacent pairs, kernel of constant words, independent rows, and rowspace equal to all even-parity words.

**Prerequisites.** M01, M02, M03.

**Conceptual connection.** Full row rank and the all-ones vector enable exact logical quotient arguments without dropping redundant rows of the other matrix.

**Canonical sources.** [Anchor §IV.A; Fig. 6](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M11 Hypergraph-product structure

**Central question.** Why are there two sorts of physical qubits in a hypergraph product?

**Understanding target.** Read a Kronecker product as a pair-indexed matrix. An r-by-m matrix and an (L−1)-by-L matrix produce a bit–bit block of mL entries and a check–check block of r(L−1) entries.

**Prerequisites.** M03, M07, M08, M10.

**Conceptual connection.** Both blocks are needed for the CSS identity; all check–check coordinates, even those corresponding to dependent rows, are counted.

**Canonical sources.** [Anchor §II.B.1; II.B.2; IV.A](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M12 The complete operational question

**Central question.** Can physical permutations realize every in-block CNOT circuit while distance grows in a sparse code?

**Understanding target.** Identify full logical GL(k,2) in a chosen computational basis, code-preserving qubit permutations, distance, check weight, and total incidence as separate requirements.

**Prerequisites.** M01–M11.

**Conceptual connection.** The target is a length–distance trade-off under a symmetry constraint, not implementation of every logical Clifford gate.

**Canonical sources.** [scientific account](../science/README.md); [related work](../references/README.md); [parameter frontier](../science/05_parameter_frontier.md); [logical action](../science/04_logical_action.md).

## Phase II: narrative/innovation

### M13 Counting complete flags

**Central question.** How many seed labels does flag geometry require?

**Understanding target.** There are $`2^k-1`$ choices of first line; finish a flag in the quotient space of one lower dimension. Iterate to obtain $`M=\prod_{j=1}^k(2^j-1)`$. There are k−1 type copies per flag, giving m=(k−1)M.

**Prerequisites.** M04, M05, M12.

**Conceptual connection.** The count fixes the leading length exponent while the labels carry a natural GL action.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M14 Panels of three flags

**Central question.** Why does changing just one intermediate subspace have three choices?

**Understanding target.** Freeze every subspace except the one at type i; the replacements are the three lines of the binary two-dimensional quotient $`V_{i+1}/V_{i-1}`$. A flag belongs to one panel of each type.

**Prerequisites.** M04, M13.

**Conceptual connection.** Panels are the bounded-size geometry that supplies both parity and equality checks.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M15 Tying type copies

**Central question.** How is one value retained across copies of a flag?

**Understanding target.** Adjacent type copies are tied by weight-two equalities; each copy meets at most two tie checks. All copies of a flag then share one value.

**Prerequisites.** M03, M13, M14.

**Conceptual connection.** A path of pairwise equalities has the desired global constraint without one growing-weight check.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M16 Two panel rules

**Central question.** Why treat type one differently from the higher types?

**Understanding target.** Type one imposes a single three-way parity. At each higher type impose all three pairwise equalities. The higher-type flags share a first line; the lowest type connects the three lines of a plane.

**Prerequisites.** M03, M14, M15.

**Conceptual connection.** Retaining the redundant triangle of equalities preserves the action on the actual check list, unlike an arbitrary spanning tree.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M17 Connectivity within a fixed-line fibre

**Central question.** Why are values of all flags with the same first line equal?

**Understanding target.** Pass to the quotient by the fixed line. Move a desired line into position by changing one intermediate subspace, then induct through successive quotients. Higher-type panel moves connect all such flags.

**Prerequisites.** M04, M14, M15, M16.

**Conceptual connection.** Local equalities force a global value function on nonzero vectors instead of independent flag values.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M18 Additivity and exact linearity

**Central question.** Why does the first-type parity rule characterize linear functions?

**Understanding target.** Distinct nonzero vectors v,w span a plane with nonzero vectors v,w,v+w; this plane extends to a flag, supplying $`f(v+w)=f(v)+f(w)`$. Set f(0)=0; the equal-input and zero-input cases complete additivity. Conversely any linear function satisfies the listed rules.

**Prerequisites.** M06, M16, M17.

**Conceptual connection.** The conclusion identifies the whole kernel exactly, not just a set of words contained in it.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M19 Exact seed dimension and distance

**Central question.** How do linearity and flag multiplicity determine all nonzero word weights?

**Understanding target.** The kernel dimension is k. All first lines occur equally often; each nonzero linear function is one on $`2^{k-1}`$ of the $`2^k-1`$ nonzero vectors. Hence $`D=m2^{k-1}/(2^k-1)`$.

**Prerequisites.** M06, M13, M17, M18.

**Conceptual connection.** The seed is a uniform repetition of simplex evaluations, and every nonzero word has this exact weight.

**Canonical sources.** [scientific account](../science/02_flag_seed.md); [finite verification](../verification/README.md).

### M20 Symmetric and sparse check presentation

**Central question.** Can the complete list of checks stay bounded and equivariant?

**Understanding target.** Count tie, parity, and equality rows to obtain $`r=(2k-4)M+M/3`$. Each row has weight at most three and each column at most four. A linear map preserves flag type and sends every listed check to one of the same kind.

**Prerequisites.** M03, M05, M13–M19.

**Conceptual connection.** The important object is a specific Tanner presentation with literal row and column permutations, not just an invariant code.

**Canonical sources.** [scientific account](../science/02_flag_seed.md).

### M21 Quantum product and commutation

**Central question.** How does the repetition product produce two commuting types of quantum checks?

**Understanding target.** Read $`H_X=[H\otimes I_L, I_r\otimes Q^T]`$ and $`H_Z=[I_m\otimes Q,H^T\otimes I_{L-1}]`$. Their product $`H_{X} H_{Z}^T`$ vanishes by cancellation of the two identical tensor terms over the binary field.

**Prerequisites.** M07, M10, M11, M20.

**Conceptual connection.** The bit–bit and check–check blocks together produce valid CSS stabilizers and length N=mL+r(L−1).

**Canonical sources.** [Anchor §IV.A](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M22 Bounding both check size and incidence

**Central question.** Why is this product qLDPC at every size?

**Understanding target.** Combine row/column bounds for the seed and path: X rows have weight at most five and Z rows at most six; bit–bit qubits have total incidence at most six and check–check qubits at most five.

**Prerequisites.** M09, M10, M20, M21.

**Conceptual connection.** The bounds charge every actual listed X and Z row, without pruning redundant checks or assuming geometry.

**Canonical sources.** [Anchor §II.A.2](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M23 The Z logical quotient

**Central question.** What completely distinguishes Z logical classes?

**Understanding target.** For blocks A,B, a Z cycle obeys $`HA+BQ=0`$. The sum $`s=A\mathbf1_L`$ is in the seed kernel and is invariant under boundaries. If it vanishes, each row of A is even; path rowspace and full row rank eliminate both blocks.

**Prerequisites.** M08, M10, M19, M21.

**Conceptual connection.** The sum is a complete invariant of Z logical classes, not merely a sufficient witness of nontriviality.

**Canonical sources.** [Anchor §II.B.1](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M24 The X logical quotient

**Central question.** What completely distinguishes X logical classes?

**Understanding target.** Use $`AQ^T+H^TB=0`$ to see that all columns of A have the same class modulo the image of $`H^T`$. A zero class lets X boundaries remove A; path prefix recursion then removes B using columns in the kernel of $`H^T`$.

**Prerequisites.** M08, M10, M19, M21, M23.

**Conceptual connection.** The X quotient is the dual of the Z quotient and does not require the seed's check rows to be independent.

**Canonical sources.** [Anchor §II.B.1](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md).

### M25 Two exact distances and encoded dimension

**Central question.** How does the quotient structure yield matching weight lower and upper bounds?

**Understanding target.** For nonzero Z class, summing columns needs at least the invariant's weight; put a minimum seed word in one column to attain $`d_Z=D`$. Every column of a nontrivial X cycle is nonzero; repeat an appropriate unit vector to attain $`d_X=L`$. Each quotient has dimension k, so $`d=\min(D,L)`$.

**Prerequisites.** M19, M23, M24.

**Conceptual connection.** The exact quantum distance and dimension follow from explicit proof, not from finite enumeration or assuming full seed row rank.

**Canonical sources.** [Anchor §II.B.1; IV.A](QLDPC_BRIDGE.md#targeted-reading-from-the-single-anchor); [scientific account](../science/03_hypergraph_product.md); [finite verification](../verification/README.md).

### M26 Lifting seed permutations

**Central question.** Why does an invariant classical presentation become a physical quantum symmetry?

**Understanding target.** Permute seed variable labels in the bit–bit block and check labels in the check–check block, leaving all path labels untouched. The action maps the complete list of X and Z checks to itself.

**Prerequisites.** M05, M20, M21, M23, M24.

**Conceptual connection.** A matrix symmetry that permutes rows and columns produces an actual qubit permutation, stronger than invariance of an abstract rowspace.

**Canonical sources.** [scientific account](../science/04_logical_action.md).

### M27 The logical CNOT group

**Central question.** Which logical gate does a lifted permutation implement?

**Understanding target.** The Z parameter transforms by $`g^{-T}`$ and its dual X parameter by g. These are the actions of the computational linear map $`|u\rangle\mapsto|gu\rangle`$ in the matching basis. Physical coordinate permutations preserve the positive pure X and Z signs; equality of the action on the logical Pauli generators then fixes the logical unitary up to a global phase.

**Prerequisites.** M05, M08, M23–M26.

**Conceptual connection.** Transvections generate all in-block CNOT circuits; this does not implement arbitrary logical Clifford gates by permutations.

**Canonical sources.** [scientific account](../science/04_logical_action.md).

### M28 The length–distance frontier

**Central question.** How do choices of the repetition length change the guarantee?

**Understanding target.** Combine $`N=mL+r(L-1)`$ with $`\log_2 M=k(k+1)/2+O(1)`$. Choosing $`L=2^k`$ gives distance $`2^k`$ and leading length exponent $`k^2/2`$; choosing $`L=D`$ gives distance of order $`\sqrt N`$ and leading length exponent $`k^2`$.

**Prerequisites.** M13, M19, M20, M25, M27.

**Conceptual connection.** The two choices are points on one parameterized family, not separate constructions or claims of distance-optimality for the entire frontier.

**Canonical sources.** [scientific account](../science/05_parameter_frontier.md).

### M29 Comparison and finite evidence

**Central question.** What establishes the result, and what remains outside it?

**Understanding target.** Distinguish the bounded-weight published converse for full logical CNOT symmetry (applicable when the distance exceeds the check-weight bound) from the new construction reaching its leading exponent at a growing distance. Finite rank, kernel-word, permutation, incidence, and commutation checks test concrete examples; analytic proofs establish general identities.

**Prerequisites.** M19–M28.

**Conceptual connection.** Matching a leading exponent is not finite-size optimality, geometry-constrained routing, a decoder threshold, or practical speedup.

**Canonical sources.** [scientific account](../science/06_prior_work_and_limits.md); [related work](../references/README.md); [finite verification](../verification/README.md).

### M30 The complete scientific story

**Central question.** What is the price for full logical CNOT symmetry in this bounded-degree family?

**Understanding target.** Explain the whole route from mixed panels through the repeated-simplex kernel and HGP exact distances to logical GL symmetry, then the tunable length–distance frontier. Distinguish the growing distance from the vanishing encoding rate.

**Prerequisites.** M01–M29.

**Conceptual connection.** The mathematics certifies sparse checks and abstract physical permutations; syndrome circuits, physical routing, and noise thresholds remain separate resources and tasks.

**Canonical sources.** [scientific account](../science/README.md); [parameter frontier](../science/05_parameter_frontier.md); [logical action](../science/04_logical_action.md).
