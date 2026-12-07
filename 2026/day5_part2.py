BUTTONS = open(0).read().strip().split()


def press_button(val):
    for butt in BUTTONS:
        if "*" in butt:
            yield str(int(val) * int(butt[2:-1]))
        elif "/" in butt:
            yield str(int(val) // int(butt[2:-1]))
        elif "->" in butt:
            yield val.replace(butt[1], butt[-2])
        elif "oct" in butt:
            yield oct(int(val))[2:]
        elif "bksp" in butt:
            yield "0" if len(val) == 1 else val[:-1]
        else:
            yield butt[1] if val == "0" else val + butt[1]


visited = set()
to_visit = {"0"}
while len(to_visit) > 0:
    val = to_visit.pop()
    if val in visited:
        continue
    visited.add(val)
    for next_val in press_button(val):
        if len(next_val) <= 4:
            to_visit.add(next_val)
print(sum(map(int, visited)))
