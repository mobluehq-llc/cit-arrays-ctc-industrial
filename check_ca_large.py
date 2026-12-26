"""Check a constrained covering array whose model is too large to list every configuration.

Usage: python3 -I check_ca_large.py <folder>   (folder holds run.model, run.cons, best.rows.json)
       python3 -I check_ca_large.py <folder> <model folder> <strength>
       (rows from <folder>, run.model and run.cons from <model folder>, strength as given)

Same file formats and same rule as check_ca.py: a t-way combination is required if
some configuration satisfying every constraint contains it. Instead of listing all
configurations, each combination is tested exactly by a backtracking search over the
parameters that appear in constraints (the others can take any value). Standard library only.
"""
import itertools, json, os, sys
sys.setrecursionlimit(10000)
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_ca.py")).read().split("def main")[0], "check_ca.py", "exec"))

def main():
    d = sys.argv[1]
    m = sys.argv[2] if len(sys.argv) > 2 else d
    t, k, sizes, offs = read_model(os.path.join(m, "run.model"))
    if len(sys.argv) > 3:
        t = int(sys.argv[3])
    clauses = read_cons(os.path.join(m, "run.cons"))
    rows = [tuple(r) for r in json.load(open(os.path.join(d, "best.rows.json")))["rows"]]
    for r in rows:
        if len(r) != k or any(not isinstance(v, int) or not 0 <= v < sizes[i] for i, v in enumerate(r)):
            raise SystemExit("MISMATCH malformed row %r" % (r,))
    param_of = {}
    for p in range(k):
        for v in range(sizes[p]):
            param_of[offs[p] + v] = p
    cl = [[(param_of[g], g - offs[param_of[g]], neg) for g, neg in c] for c in clauses]
    cvars = sorted({p for c in cl for p, _, _ in c})

    def ok(a):  # no clause is already false under the partial assignment a
        for c in cl:
            if all(p in a for p, _, _ in c) and not any((a[p] == v) != neg for p, v, neg in c):
                return False
        return True

    cache = {}
    def extendable(a):
        key = tuple(sorted((p, v) for p, v in a.items() if p in cvars))
        if key in cache:
            return cache[key]
        b = dict(key)
        free = [p for p in cvars if p not in b]
        def bt(i):
            if not ok(b):
                return False
            if i == len(free):
                return True
            for v in range(sizes[free[i]]):
                b[free[i]] = v
                if bt(i + 1):
                    return True
            del b[free[i]]
            return False
        cache[key] = bt(0)
        return cache[key]

    violating = sum(not satisfies(r, offs, clauses) for r in rows)
    required = uncovered = 0
    for cols in itertools.combinations(range(k), t):
        have = {tuple(r[i] for i in cols) for r in rows}
        for v in itertools.product(*[range(sizes[i]) for i in cols]):
            if extendable(dict(zip(cols, v))):
                required += 1
                uncovered += v not in have
    print("strength %d parameters %d domains %s constraints %d" % (t, k, sizes, len(clauses)))
    print("rows %d distinct %d violating_rows %d required_t_tuples %d uncovered %d" % (len(rows), len(set(rows)), violating, required, uncovered))
    ok_all = violating == 0 and uncovered == 0 and len(set(rows)) == len(rows)
    print("RESULT", "PASS" if ok_all else "FAIL")
    sys.exit(0 if ok_all else 1)

main()
