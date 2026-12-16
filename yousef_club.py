# Puzzle 2 - Robotics Club Rules (rules 6 to 10)
# Logic type: First Order Logic, inference: Forward Chaining

# ---------- Knowledge Base ----------
# Facts (atoms with constants only)
facts = [
    ("Father", "Mahmoud", "Hassan"),   # rule 1
    ("Father", "Mahmoud", "Karim"),    # rule 1
    ("Father", "Hassan", "Ali"),       # rule 2
    ("Father", "Karim", "Sara"),       # rule 2
    ("Brother", "Hassan", "Karim"),    # rule 3
    ("ClubMember", "Ali"),             # rule 6
    ("ClubMember", "Sara"),            # rule 6
    ("WorksOn", "Ali", "Drone"),       # rule 7
    ("WorksOn", "Sara", "Chatbot"),    # rule 7
]

# Rules: (list of conditions, conclusion). Words starting with ? are variables
rules = [
    # --- family rules (rules 4-5, from Omar's part) ---
    # rule 4: brotherhood is symmetric
    ([("Brother", "?x", "?y")],
     ("Brother", "?y", "?x")),
    # rule 5: brother of a father is the paternal uncle
    ([("Brother", "?x", "?y"), ("Father", "?y", "?z")],
     ("PaternalUncle", "?x", "?z")),
    # --- club rules (my part) ---
    # rule 8: works on the Chatbot -> knows Python
    ([("WorksOn", "?x", "Chatbot")],
     ("Knows", "?x", "Python")),
    # rule 9: works on the Drone -> knows C++
    ([("WorksOn", "?x", "Drone")],
     ("Knows", "?x", "C++")),
    # rule 10: paternal uncle of a club member -> sponsor of the club
    ([("ClubMember", "?y"), ("PaternalUncle", "?x", "?y")],
     ("Sponsor", "?x")),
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

# Q1: who are the sponsors of the club?
sponsors = sorted(f[1] for f in kb if f[0] == "Sponsor")
print("\nQ1) Sponsors of the club:", sponsors)

# Q2: who knows Python?
python_people = sorted(f[1] for f in kb if f[0] == "Knows" and f[2] == "Python")
print("Q2) People who know Python:", python_people)
