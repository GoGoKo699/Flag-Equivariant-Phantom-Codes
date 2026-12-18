#!/usr/bin/env python3
"""Exact finite checks for the flag--repetition CSS construction.

The program uses only the Python standard library and exact binary arithmetic.
It verifies seed kernels, weight and incidence counts, the induced sparse
check-permutation actions, and (for k=3) full quantum stabilizer dimensions and
logical actions. Quantum minimum distance is NOT established by enumeration:
the displayed value is a consequence of the general distance proof.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product
import json
from math import prod

Vector = int
Subspace = frozenset[Vector]
Flag = tuple[Subspace, ...]
Matrix = tuple[Vector, ...]  # columns, encoded as bit masks
Support = tuple[int, ...]


def bits(indices) -> int:
    result = 0
    for i in indices:
        mask = 1 << i
        if result & mask:
            raise ValueError("duplicate binary support coordinate")
        result |= mask
    return result


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def lincomb(vectors, coefficients: int) -> int:
    result = 0
    for i, value in enumerate(vectors):
        if coefficients >> i & 1:
            result ^= value
    return result


class BinarySpan:
    """Sparse pivot dictionary for exact GF(2) row-space tests."""

    def __init__(self, vectors=()):
        self.pivots: dict[int, int] = {}
        for v in vectors:
            self.add(v)

    def add(self, v: int) -> bool:
        while v:
            p = v.bit_length() - 1
            if p not in self.pivots:
                self.pivots[p] = v
                return True
            v ^= self.pivots[p]
        return False

    def __len__(self) -> int:
        return len(self.pivots)

    def contains(self, v: int) -> bool:
        # Leading-pivot elimination suffices for a membership query.
        while v:
            p = v.bit_length() - 1
            row = self.pivots.get(p)
            if row is None:
                return False
            v ^= row
        return True


def rank(vectors) -> int:
    return len(BinarySpan(vectors))


def subspace_key(sp: Subspace):
    return tuple(sorted(sp))


def extend_one(sp: Subspace, v: Vector) -> Subspace:
    return sp | frozenset(x ^ v for x in sp)


def complete_flags(k: int) -> tuple[Flag, ...]:
    """All flags with one represented subspace of each dimension 1..k-1."""
    if k < 2:
        raise ValueError("this construction requires k >= 2")
    flags: list[Flag] = [()]
    for _ in range(1, k):
        next_flags = []
        for flag in flags:
            previous = flag[-1] if flag else frozenset({0})
            extensions = {extend_one(previous, v) for v in range(1 << k)
                          if v not in previous}
            for subspace in sorted(extensions, key=subspace_key):
                next_flags.append(flag + (subspace,))
        flags = next_flags
    expected = prod((1 << j) - 1 for j in range(1, k + 1))
    assert len(flags) == expected == len(set(flags))
    return tuple(flags)


def first_line(flag: Flag) -> Vector:
    return next(v for v in flag[0] if v)


def transform_flag(flag: Flag, matrix: Matrix) -> Flag:
    return tuple(frozenset(lincomb(matrix, v) for v in sp) for sp in flag)


def all_gl(k: int):
    for matrix in product(range(1, 1 << k), repeat=k):
        if rank(matrix) == k:
            yield matrix


def elementary_transvections(k: int):
    """The full elementary set I+E_ij, i != j, generates GL(k,2)."""
    for i in range(k):
        for j in range(k):
            if i != j:
                columns = [1 << a for a in range(k)]
                columns[j] ^= 1 << i
                yield tuple(columns)


def mapped_support(row: Support, coordinate_map: tuple[int, ...]) -> Support:
    return tuple(sorted(coordinate_map[i] for i in row))


def mapped_mask(v: int, coordinate_map: tuple[int, ...]) -> int:
    result = 0
    while v:
        low = v & -v
        result |= 1 << coordinate_map[low.bit_length() - 1]
        v ^= low
    return result


@dataclass(frozen=True)
class Seed:
    k: int
    flags: tuple[Flag, ...]
    rows: tuple[Support, ...]

    @property
    def n(self):
        return (self.k - 1) * len(self.flags)

    @property
    def m(self):
        return len(self.rows)

    def column(self, flag_index: int, typ: int):
        # typ is zero-based; mathematical panel types start at one.
        return flag_index * (self.k - 1) + typ

    def codeword(self, a: Vector):
        return bits(self.column(j, i)
                    for j, f in enumerate(self.flags)
                    if dot(a, first_line(f))
                    for i in range(self.k - 1))

    def action(self, matrix: Matrix):
        flag_index = {f: j for j, f in enumerate(self.flags)}
        flag_perm = tuple(flag_index[transform_flag(f, matrix)] for f in self.flags)
        p = tuple(self.column(flag_perm[j], i) for j in range(len(self.flags))
                  for i in range(self.k - 1))
        assert len(set(p)) == self.n
        row_index = {r: j for j, r in enumerate(self.rows)}
        q = tuple(row_index[mapped_support(row, p)] for row in self.rows)
        assert len(set(q)) == self.m
        # This verifies the matrix identity via exact mapped row supports.
        return p, q


def build_seed(k: int) -> Seed:
    flags = complete_flags(k)
    rows: list[Support] = []
    def coordinate(j, typ):
        return j * (k - 1) + typ
    # For a single flag tie adjacent type copies together.
    for j, _flag in enumerate(flags):
        for typ in range(k - 2):
            rows.append((coordinate(j, typ), coordinate(j, typ + 1)))
    # A panel is a complete flag with one subspace omitted.
    for typ in range(k - 1):
        panels: dict[Flag, list[int]] = {}
        for j, flag in enumerate(flags):
            panels.setdefault(flag[:typ] + flag[typ + 1:], []).append(j)
        for indices in panels.values():
            assert len(indices) == 3
            x, y, z = [coordinate(j, typ) for j in indices]
            if typ == 0:
                rows.append((x, y, z))
            else:
                rows.extend(((x, y), (x, z), (y, z)))
    rows = [tuple(sorted(r)) for r in rows]
    assert len(rows) == len(set(rows))
    M = len(flags)
    assert len(rows) == 2 * (k - 2) * M + M // 3
    return Seed(k, flags, tuple(rows))


def inverse_transpose_unit(matrix: Matrix, i: int) -> int:
    """Solve matrix^T * coefficient = e_i exactly for small k."""
    k = len(matrix)
    target = 1 << i
    solutions = [a for a in range(1 << k)
                 if sum(dot(a, col) << j for j, col in enumerate(matrix)) == target]
    assert len(solutions) == 1
    return solutions[0]


def seed_checks(k: int, all_actions: bool = False):
    seed = build_seed(k)
    n, m = seed.n, seed.m
    parity_rows = tuple(bits(r) for r in seed.rows)
    assert rank(parity_rows) == n - k
    # Explicitly check every nonzero codeword in the claimed k-dimensional kernel.
    d = n * (1 << (k - 1)) // ((1 << k) - 1)
    for a in range(1, 1 << k):
        v = seed.codeword(a)
        assert v.bit_count() == d
        assert all(dot(v, row) == 0 for row in parity_rows)
    counts = Counter(i for row in seed.rows for i in row)
    assert len(counts) == n
    row_max = max(map(len, seed.rows))
    col_max = max(counts.values())
    assert row_max <= 3 and col_max <= 4
    matrices = tuple(all_gl(k) if all_actions else elementary_transvections(k))
    for g in matrices:
        p, _q = seed.action(g)
        for i in range(k):
            a = inverse_transpose_unit(g, i)
            assert mapped_mask(seed.codeword(1 << i), p) == seed.codeword(a)
    if all_actions:
        assert len(matrices) == prod(((1 << k) - (1 << j)) for j in range(k))
    return seed, {
        "k": k,
        "flag_count": len(seed.flags),
        "seed_columns": n,
        "seed_rows": m,
        "verified_seed_rank": n - k,
        "verified_seed_distance": d,
        "seed_row_weight_max": row_max,
        "seed_column_weight_max": col_max,
        "checked_seed_actions": len(matrices),
        "seed_action_scope": "all GL(k,2)" if all_actions else "elementary generators of GL(k,2)",
    }


@dataclass(frozen=True)
class QuantumHGP:
    seed: Seed
    L: int
    hx: tuple[Support, ...]
    hz: tuple[Support, ...]

    @property
    def N(self):
        return self.seed.n * self.L + self.seed.m * (self.L - 1)

    def a(self, c: int, j: int):
        return c * self.L + j

    def b(self, r: int, t: int):
        return self.seed.n * self.L + r * (self.L - 1) + t

    def qubit_action(self, p, q):
        return (tuple(self.a(p[c], j) for c in range(self.seed.n) for j in range(self.L))
                + tuple(self.b(q[r], t) for r in range(self.seed.m)
                        for t in range(self.L - 1)))

    def logical_basis(self):
        """Dual, phase-free X and Z representatives for the logical k qubits."""
        codewords = tuple(self.seed.codeword(1 << i) for i in range(self.seed.k))
        z_basis = tuple(bits(self.a(c, 0) for c in range(self.seed.n) if word >> c & 1)
                        for word in codewords)
        x_basis = []
        for i in range(self.seed.k):
            j = next(j for j, f in enumerate(self.seed.flags) if first_line(f) == 1 << i)
            c = self.seed.column(j, 0)
            x_basis.append(bits(self.a(c, t) for t in range(self.L)))
        return tuple(x_basis), z_basis


def build_hgp(seed: Seed, L: int) -> QuantumHGP:
    if L < 2:
        raise ValueError("repetition path length must be >=2")
    n, m = seed.n, seed.m
    def a(c, j):
        return c * L + j
    def b(r, t):
        return n * L + r * (L - 1) + t
    incident = [[] for _ in range(n)]
    for r, row in enumerate(seed.rows):
        for c in row:
            incident[c].append(r)
    hx = []
    for r, row in enumerate(seed.rows):
        for j in range(L):
            supp = [a(c, j) for c in row]
            if j > 0:
                supp.append(b(r, j - 1))
            if j < L - 1:
                supp.append(b(r, j))
            hx.append(tuple(sorted(supp)))
    hz = []
    for c in range(n):
        for t in range(L - 1):
            hz.append(tuple(sorted([a(c, t), a(c, t + 1)]
                                   + [b(r, t) for r in incident[c]])))
    return QuantumHGP(seed, L, tuple(hx), tuple(hz))


def quantum_checks(seed: Seed, L: int, all_actions=True):
    code = build_hgp(seed, L)
    hx_masks = tuple(bits(row) for row in code.hx)
    hz_masks = tuple(bits(row) for row in code.hz)
    assert all(dot(x, z) == 0 for x in hx_masks for z in hz_masks)
    x_span, z_span = BinarySpan(hx_masks), BinarySpan(hz_masks)
    assert code.N - len(x_span) - len(z_span) == seed.k
    x_basis, z_basis = code.logical_basis()
    for i in range(seed.k):
        assert all(dot(x_basis[i], z) == 0 for z in hz_masks)
        assert all(dot(z_basis[i], x) == 0 for x in hx_masks)
        assert not x_span.contains(x_basis[i])
        assert not z_span.contains(z_basis[i])
        assert all(dot(x_basis[i], z_basis[j]) == int(i == j) for j in range(seed.k))
    qubit_incidence = Counter(c for row in code.hx + code.hz for c in row)
    max_x, max_z = max(map(len, code.hx)), max(map(len, code.hz))
    max_degree = max(qubit_incidence.values())
    assert max_x <= 5 and max_z <= 6 and max_degree <= 6
    matrices = tuple(all_gl(seed.k) if all_actions else elementary_transvections(seed.k))
    for g in matrices:
        p, q = seed.action(g)
        permutation = code.qubit_action(p, q)
        assert len(set(permutation)) == code.N
        # The permutation preserves the *selected check presentation*, not only
        # the stabilizer span. It permutes each row according to its seed index.
        for r in range(seed.m):
            for j in range(L):
                assert mapped_support(code.hx[r * L + j], permutation) == code.hx[q[r] * L + j]
        for c in range(seed.n):
            for t in range(L - 1):
                assert mapped_support(code.hz[c * (L - 1) + t], permutation) == code.hz[p[c] * (L - 1) + t]
        for i in range(seed.k):
            # Compare against exactly the correct GL and inverse-transpose
            # actions in dual logical bases, modulo the respective stabilizers.
            moved_x = mapped_mask(x_basis[i], permutation)
            desired_x = lincomb(x_basis, g[i])
            assert x_span.contains(moved_x ^ desired_x)
            moved_z = mapped_mask(z_basis[i], permutation)
            desired_z = lincomb(z_basis, inverse_transpose_unit(g, i))
            assert z_span.contains(moved_z ^ desired_z)
    return {
        "quantum_qubits": code.N,
        "repetition_length": L,
        "verified_rank_X": len(x_span),
        "verified_rank_Z": len(z_span),
        "verified_logical_qubits": seed.k,
        "verified_CSS_commutation": True,
        "verified_dual_logical_basis": True,
        "quantum_X_check_weight_max": max_x,
        "quantum_Z_check_weight_max": max_z,
        "quantum_qubit_incidence_max": max_degree,
        "checked_quantum_actions": len(matrices),
        "quantum_action_scope": "all GL(k,2)" if all_actions else "elementary generators of GL(k,2)",
        "verified_exact_check_and_logical_actions": True,
    }


def predicted_parameters(seed: Seed, L: int, verified_seed_distance: int):
    return {
        "qubits": seed.n * L + seed.m * (L - 1),
        "logical_qubits": seed.k,
        "distance": min(verified_seed_distance, L),
        "distance_evidence": "general HGP distance proof, not quantum weight enumeration",
    }


def run():
    results = []
    for k in (3, 4):
        seed, result = seed_checks(k, all_actions=(k == 3))
        L = 1 << k
        result["HGP_parameters_from_proved_formula"] = predicted_parameters(
            seed, L, result["verified_seed_distance"])
        if k == 3:
            result["quantum_finite_checks"] = quantum_checks(seed, L)
        results.append(result)
    return {"status": "passed", "binary_arithmetic": "exact", "results": results}


def main():
    if not __debug__:
        raise SystemExit("Run this verifier without Python's -O option.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    print(json.dumps(run(), indent=2))


if __name__ == "__main__":
    main()
