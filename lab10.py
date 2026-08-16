facts = ["honest"]

rules = [
    ("autocrat", "evil"),
    ("honest", "greedy"),
    ("greedy", "autocrat")
]

changed = True

while changed:

    changed = False

    for condition, conclusion in rules:

        if condition in facts:

            if conclusion not in facts:
                facts.append(conclusion)
                changed = True


print("Derived Facts:")

for fact in facts:
    print("Ram is", fact)

if "evil" in facts:
    print("\nTherefore, Ram is evil.")