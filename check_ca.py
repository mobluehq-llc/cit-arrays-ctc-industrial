"""Check a constrained covering array (CASA model and constraint format).

Usage: python3 -I check_ca.py <folder>   (folder holds run.model, run.cons, best.rows.json)

A t-way combination is required if it appears in at least one configuration that
satisfies every constraint. All valid configurations are listed explicitly, so the
check is exact. Standard library only.
"""
import itertools, json, os, sys

def read_model(path):
    tok = open(path).read().split()
    t, k = int(tok[0]), int(tok[1])
    sizes = [int(x) for x in tok[2:2 + k]]
    if len(tok) != 2 + k:
        raise SystemExit("MISMATCH model: unexpected tokens")
    offs = [sum(sizes[:i]) for i in range(k)]
    return t, k, sizes, offs

def read_cons(path):
    tok = open(path).read().split()
    pos = 0
    def take():
        nonlocal pos
        pos += 1
        return tok[pos - 1]
    clauses = []
    for _ in range(int(take())):
        lits = []
        for _ in range(int(take())):
            sign = take()
            if sign not in ("+", "-"):
                raise SystemExit("MISMATCH constraint sign %r" % sign)
            lits.append((int(take()), sign == "-"))
        clauses.append(lits)
    if pos != len(tok):
        raise SystemExit("MISMATCH constraints: trailing tokens")
    return clauses

def satisfies(row, offs, clauses):
    present = {offs[p] + v for p, v in enumerate(row)}
    # Each clause is a disjunction: "+ g" means value g is chosen, "- g" means it is not.
    return all(any((g in present) != neg for g, neg in c) for c in clauses)

def main():
    d = sys.argv[1]
    t, k, sizes, offs = read_model(os.path.join(d, "run.model"))
    clauses = read_cons(os.path.join(d, "run.cons"))
    rows = [tuple(r) for r in json.load(open(os.path.join(d, "best.rows.json")))["rows"]]
    for r in rows:
        if len(r) != k or any(not isinstance(v, int) or not 0 <= v < sizes[i] for i, v in enumerate(r)):
            raise SystemExit("MISMATCH malformed row %r" % (r,))
    valid = [c for c in itertools.product(*[range(s) for s in sizes]) if satisfies(c, offs, clauses)]
    violating = sum(not satisfies(r, offs, clauses) for r in rows)
    required = covered = uncovered = 0
    for cols in itertools.combinations(range(k), t):
        need = {tuple(c[i] for i in cols) for c in valid}
        have = {tuple(r[i] for i in cols) for r in rows}
        required += len(need)
        uncovered += len(need - have)
    print("strength %d parameters %d domains %s constraints %d valid_configurations %d" % (t, k, sizes, len(clauses), len(valid)))
    print("rows %d distinct %d violating_rows %d required_t_tuples %d uncovered %d" % (len(rows), len(set(rows)), violating, required, uncovered))
    ok = violating == 0 and uncovered == 0 and len(set(rows)) == len(rows)
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
