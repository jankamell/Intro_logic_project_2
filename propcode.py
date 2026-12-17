fathers = {
    ("Mahmoud", "Hassan"),
    ("Mahmoud", "Karim"),
    ("Hassan", "Ali"),
    ("Karim", "Sara"),
}

brothers = {("Hassan", "Karim")}
club_members = {"Ali", "Sara"}

for x, y in list(brothers):
    brothers.add((y, x))

uncles = set()
for x, y in brothers:
    for father, z in fathers:
        if y == father and x != z:
            uncles.add((x, z))

sponsors = set()
for uncle, person in uncles:
    if person in club_members:
        sponsors.add(uncle)

print("Brothers:", sorted(brothers))
print("Uncles:", sorted(uncles))
print("Sponsors:", sorted(sponsors))