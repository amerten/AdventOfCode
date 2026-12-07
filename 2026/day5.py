from itertools import product


def press_button(val, butt):
    if "*" in butt:
        return str(int(val) * int(butt[2:-1]))
    elif "/" in butt:
        return str(int(val) // int(butt[2:-1]))
    elif "->" in butt:
        return val.replace(butt[1], butt[-2])
    elif "oct" in butt:
        return oct(int(val))[2:]
    elif "bksp" in butt:
        return "0" if len(val) == 1 else val[:-1]
    else:
        return val + butt[1]


all_n = set()
buttons = open(0).read().strip().split()
for i in range(1, 4):
    for comb in product(buttons, repeat=i):
        val = "0"
        for c in comb:
            val = press_button(val, c)
        all_n.add(int(val))
print(sum(all_n))
