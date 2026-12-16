# Puzzle 2 - Registration Rules (rules 11 to 16)
# Logic type: First Order Logic, inference: Forward Chaining

# ---------- Knowledge Base ----------
# Facts (atoms with constants only)
facts = [
    ("Prereq", "CS101", "AI201"),      # rule 11
    ("Prereq", "AI201", "AI311"),      # rule 11
    ("Prereq", "MATH201", "AI311"),    # rule 11
    ("Student", "Ali"),                # rule 12
    ("Student", "Sara"),               # rule 12
    ("Passed", "Ali", "AI201"),        # rule 13
    ("Passed", "Ali", "MATH201"),      # rule 13
    ("Passed", "Sara", "AI201"),       # rule 13
]

# Rules: (list of conditions, conclusion). Words starting with ? are variables
rules = [
    # rule 14: passed a course -> passed its prerequisites
    ([("Student", "?x"), ("Passed", "?x", "?c"), ("Prereq", "?p", "?c")],
     ("Passed", "?x", "?p")),
    # rule 15: passed AI201 and MATH201 -> can register AI311
    ([("Student", "?x"), ("Passed", "?x", "AI201"), ("Passed", "?x", "MATH201")],
     ("CanRegister", "?x", "AI311")),
    # rule 16: can register AI311 -> eligible for advising
    ([("Student", "?x"), ("CanRegister", "?x", "AI311")],
     ("Advising", "?x")),
]


# ---------- Inference ----------
def is_var(t):
    return t.startswith("?")


def match(cond, fact, binding):
    """Try to match one condition with one fact. Return new binding or None."""
    if cond[0] != fact[0] or len(cond) != len(fact):
        return None
    b = dict(binding)
    for c, f in zip(cond[1:], fact[1:]):
        if is_var(c):
            if c in b and b[c] != f:
                return None
            b[c] = f
        elif c != f:
            return None
    return b


def find_bindings(conds, known, binding):
    """Find every binding that satisfies all conditions."""
    if not conds:
        return [binding]
    results = []
    for f in known:
        b = match(conds[0], f, binding)
        if b is not None:
            results += find_bindings(conds[1:], known, b)
    return results


def substitute(atom, binding):
    return tuple(binding.get(t, t) for t in atom)


def forward_chaining(facts, rules):
    known = set(facts)
    changed = True
    while changed:
        changed = False
        for conds, concl in rules:
            for b in find_bindings(conds, list(known), {}):
                new = substitute(concl, b)
                if new not in known:
                    known.add(new)
                    changed = True
    return known


kb = forward_chaining(facts, rules)

# ---------- Questions ----------
print("New facts inferred:")
for f in sorted(kb - set(facts)):
    print("  ", f)

# Q3: which students can register for AI311?
can_register = sorted(f[1] for f in kb if f[0] == "CanRegister" and f[2] == "AI311")
print("\nQ3) Students who can register for AI311:", can_register)

# Q4: is Ali eligible for academic advising?
print("Q4) Is Ali eligible for academic advising?", ("Advising", "Ali") in kb)
