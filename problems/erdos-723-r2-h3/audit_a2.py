#!/usr/bin/env python3
"""Check the supplied permutations and explain every added A2 blocker (Python 3)."""
import argparse
from collections import Counter
from itertools import zip_longest
from pathlib import Path


def load_pairs(matrix_file, label_file):
    with matrix_file.open("rb") as matrices, label_file.open("rb") as labels:
        for line, label in zip_longest(matrices, labels):
            if line is None or label is None:
                raise ValueError("matrix and permutation counts differ")
            tok = line.split()
            if len(tok) < 3 or tok[0] != b"a" or tok[-1] != b"0":
                raise ValueError("invalid candidate syntax")
            vs = tuple(map(int, tok[1:-1]))
            if tuple(sorted(set(vs))) != vs:
                raise ValueError("candidate positions must be increasing and unique")
            labs = tuple(map(int, label.split()))
            if sorted(labs[:43]) != list(range(43)) or sorted(labs[43:]) != list(range(43, 62)):
                raise ValueError("invalid row or column permutation")
            rows = [0] * 43
            for v in vs:
                r, col = divmod(v - 101, 100)
                if not (0 <= r < 43 and 0 <= col < 19):
                    raise ValueError("position outside the incidence block")
                rows[r] |= 1 << col
            seen_zero = False
            for r, row in enumerate(rows):
                if not row:
                    seen_zero = True
                elif seen_zero or row.bit_count() != (5 if r < 6 else 3):
                    raise ValueError("incorrect degree or non-initial row prefix")
            if len(vs) < 30:
                raise ValueError("incomplete A1 seed")
            cbits = [0] * 19
            for dst, src in enumerate(labs[43:]):
                cbits[src - 43] = 1 << dst
            packed = bytearray()
            for src in labs[:43]:
                row = rows[src]
                m = 0
                while row:
                    b = row & -row
                    m |= cbits[b.bit_length() - 1]
                    row ^= b
                packed.extend(m.to_bytes(3, "little"))
            yield vs, bytes(packed)


def header(f):
    p, scheme, nvars, nclauses = f.readline().split()
    if (p, scheme) != (b"p", b"cnf"):
        raise ValueError("wrong DIMACS header")
    return int(nvars), int(nclauses)


def audit(root, case):
    p = root / "out" / f"a2.{case}"
    b = root / "cnf" / f"a2.{case}"
    keys = set()
    blockers = Counter()
    full_keys = set()
    full = prefix = rejected = 0
    for vs, key in load_pairs(p.with_suffix(p.suffix + ".recorded"),
                              p.with_suffix(p.suffix + ".recorded.lab")):
        keys.add(key)
        if len(vs) == 141:
            full += 1
            full_keys.add(key)
            blockers[vs] += 1
        else:
            prefix += 1
    for vs, key in load_pairs(p.with_suffix(p.suffix + ".rejected"),
                              p.with_suffix(p.suffix + ".rejected.lab")):
        if key not in keys:
            raise ValueError("unmatched rejected candidate")
        blockers[vs] += 1
        rejected += 1
    with open(str(b) + ".cnf", "rb") as orig, open(str(b) + ".check.cnf", "rb") as augmented:
        v1, orig_n = header(orig)
        v2, all_n = header(augmented)
        if v1 != v2 or orig_n + full + rejected != all_n:
            raise ValueError("unexpected DIMACS dimensions")
        seen = 0
        for clause in orig:
            if clause != augmented.readline():
                raise ValueError("base clause changed")
            seen += 1
        if seen != orig_n:
            raise ValueError("wrong count in base DIMACS")
        for line in augmented:
            t = tuple(map(int, line.split()))
            if not t or t[-1] != 0 or not all(i < 0 for i in t[:-1]):
                raise ValueError("not a negative incidence blocker")
            blocker = tuple(sorted(-i for i in t[:-1]))
            if blocker not in blockers:
                raise ValueError("unexpected blocker")
            blockers[blocker] -= 1
            if blockers[blocker] == 0:
                del blockers[blocker]
        if blockers:
            raise ValueError("missing blockers")
    return full, prefix, rejected, full + rejected, len(full_keys)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("cases", type=int, nargs="*")
    args = p.parse_args()
    print("case\tfull\tprefix\trejected\tblockers\tlabelled_full_forms", flush=True)
    for case in args.cases or range(1, 67):
        if not 1 <= case <= 66:
            p.error("case must be in 1..66")
        print(case, *audit(args.input, case), sep="\t", flush=True)
