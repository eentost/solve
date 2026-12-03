"""Independent checks on the published A1 archive (not the full order-10 search)."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import sys

def require(condition, message):
    if not condition:
        raise ValueError(message)

def cases(path):
    matrices, blocks = [], []
    for no, line in enumerate(path.read_text().splitlines(), 1):
        words = line.split()
        require(words[0] == "a" and words[-1] == "0", f"{path.name}:{no}: grammar")
        literals = tuple(map(int, words[1:-1]))
        positions = [divmod(v, 100) for v in literals]
        require(all(1 <= r <= 6 and 1 <= c <= 19 for r, c in positions), "matrix range")
        require(len(literals) == len(set(literals)) == 30, "expected 30 distinct true cells")
        rows = tuple(frozenset(c for i, c in positions if i == r) for r in range(1, 7))
        require(all(len(row) == 5 for row in rows), "expected row weight five")
        require(all(len(a & b) <= 1 for a, b in combinations(rows, 2)), "row intersection")
        matrices.append(tuple(sum(1 << i for i, row in enumerate(rows) if c in row)
                              for c in range(1, 20)))
        blocks.append(tuple(sorted(-v for v in literals)))
    return matrices, Counter(blocks)

def dimacs(path):
    count = 0
    clauses = Counter()
    head = None
    for line in path.read_text().splitlines():
        words = line.split()
        if not words or words[0] == "c":
            continue
        if words[0] == "p":
            require(head is None and words[1] == "cnf" and len(words) == 4, "CNF header")
            head = tuple(map(int, words[2:]))
            continue
        require(head is not None and words[-1] == "0", "missing clause terminator")
        clause = tuple(map(int, words[:-1]))
        require(all(0 < abs(c) <= head[0] for c in clause), "CNF literal out of range")
        clauses[tuple(sorted(clause))] += 1
        count += 1
    require(head is not None and count == head[1], "CNF count")
    return head[0], clauses

def by_labels(matrix, labs):
    require(len(labs) == 25 and set(labs[:6]) == set(range(6)) and
            set(labs[6:]) == set(range(6, 25)), "invalid row/column permutation")
    return tuple(sum(((matrix[c - 6] >> r) & 1) << i for i, r in enumerate(labs[:6]))
                 for c in labs[6:])

def labels(path):
    return [list(map(int, row.split())) for row in path.read_text().splitlines()]

# Enumerate the whole row permutation group; sorting columns exhausts all
# column permutations without trusting the supplied canonical-label algorithm.
row_maps = [
    tuple(sum(((mask >> old) & 1) << new for new, old in enumerate(perm))
          for mask in range(64))
    for perm in permutations(range(6))
]
def exact_row_column_canonical(matrix):
    return min(tuple(sorted(m[mask] for mask in matrix)) for m in row_maps)

def main(base):
    rd, rd_cls = cases(base / "a1.recorded")
    rj, rj_cls = cases(base / "a1.rejected")
    require(len(rd) == 66 and len(rj) == 3300, "unexpected matrix counts")
    require(len(rd_cls + rj_cls) == len(rd) + len(rj), "duplicate blocked projections")
    n, bare = dimacs(base / "a1.cnf")
    m, check = dimacs(base / "a1.check.cnf")
    require(n == m and not (bare - check), "base clauses removed or variable count changed")
    require(check - bare == rd_cls + rj_cls, "blocking clauses and lists disagree")
    rec_labs, rej_labs = labels(base / "a1.recorded.lab"), labels(base / "a1.rejected.lab")
    require(len(rec_labs) == len(rd) and len(rej_labs) == len(rj), "label count")
    recorded = {by_labels(matrix, lab) for matrix, lab in zip(rd, rec_labs)}
    require(len(recorded) == 66, "recorded relabelings")
    require(all(by_labels(matrix, lab) in recorded for matrix, lab in zip(rj, rej_labs)),
            "a rejected matrix does not match a recorded matrix")
    require(len({exact_row_column_canonical(matrix) for matrix in rd}) == 66,
            "two recorded representatives are row/column isomorphic")
    print("PASS: 66 mutually inequivalent recorded matrices (all 720 row permutations).")
    print("PASS: 3,300 rejected matrices map to the recorded set by explicit permutations.")
    print("PASS: exactly 3,366 listed blocking clauses added; base clauses unchanged.")
    print("Scope: the published A1 CNF and its projections; not the A2 or final search.")

if __name__ == "__main__":
    main(Path(sys.argv[1]))
