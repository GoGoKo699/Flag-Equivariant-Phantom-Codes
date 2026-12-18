# Exact finite verification

The verification scripts use only the Python standard library (Python 3.10 or later) and exact binary arithmetic. No simulation library, external datasets, or floating-point tolerance is required.

From the repository root, run:

```bash
python verification/run_all.py
```

Use a normal Python invocation, not optimized mode (`python -O`), because the verifier uses assertions. This entry point runs the exact regression tests and emits a deterministic JSON summary on standard output. To exercise just the verifier or just the regression suite, use respectively `python verification/verify_flag_codes.py` and `python -m unittest discover -s verification -v`.

## What is checked

The verifier enumerates complete flags and all panel types, constructs the selected binary seed checks, and uses exact Gaussian elimination to verify the seed rank. It checks every predicted nonzero seed word, including its parity and weight. The resulting seed distance is exhaustive: the rank gives the kernel dimension, and all nonzero coefficient vectors have been enumerated.

For three logical qubits the program checks all 168 members of the general linear group. For four logical qubits it checks its 12 elementary transvection generators. The action check permutes the actual selected parity-check rows, not merely their row span.

For the three-qubit hypergraph product with repetition length eight, it checks:

- Orthogonality between every X-check and Z-check row, the two exact stabilizer ranks, and the encoded dimension.
- Maximum check weights and physical-qubit check incidence.
- Paired X- and Z-logical representatives, their centralizer conditions, and their dual pairing.
- All 168 induced physical permutations. Each must map every selected X- and Z-check row to the specified row, and the logical representatives must transform by the intended linear map and its inverse transpose, modulo their stabilizer spaces.

The two-qubit boundary case with repetition length two is tested as well. Its code has parameters [[7,2,2]], following the general formula. The scaling choice `L = 2^k` is not intended for this boundary case; the scaling claims apply at three or more logical qubits.

## Verified finite examples

- **Three logical qubits:** 21 flags, 42 seed columns, 49 seed checks, seed rank 39 and seed distance 24. Repetition length 8 gives HGP parameters [[679,3,8]].
- **Four logical qubits:** 315 flags, 945 seed columns, 1,365 seed checks, seed rank 941 and seed distance 504. Repetition length 16 gives HGP parameters [[35595,4,16]].

For the three-qubit example, the exact X- and Z-check ranks are 382 and 294; the maximum selected check weight and total qubit incidence are both five.

For the four-qubit example the program does **not** construct the whole quantum check matrix, compute quantum stabilizer ranks numerically, or enumerate quantum logical operators. It verifies the full classical seed and derives the quantum parameters from the analytical hypergraph-product formula.

Neither example uses exhaustive quantum minimum-weight enumeration: the quantum distances are established by the general analytical distance argument. Finite checks support the construction and its algebraic implementation but do not replace the asymptotic proof or establish a decoding threshold, hardware connectivity, or practical fault-tolerant performance.
