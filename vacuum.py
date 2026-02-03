def vacuum_agent(percept):
    location, status = percept

    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Right"
    elif location == "B":
        return "Left"
    else:
        return "NoOp"


percepts = [
    ("A", "Dirty"),
    ("A", "Clean"),
    ("B", "Dirty"),
    ("B", "Clean")
]

for p in percepts:
    print(vacuum_agent(p))
