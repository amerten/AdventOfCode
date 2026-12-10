from z3 import *


_vars = {}
def V(name, x=True):
    full_name = name + ("_x" if x else "_y")
    if full_name not in _vars:
        _vars[full_name] = Real(full_name)
    return _vars[full_name]


s = Solver()
for line in open(0).read().splitlines():
    e = line.split()
    if e[2] == "at":
        cx, cy = map(int, e[3].split(","))
        s.add(V(e[0]) == cx)
        s.add(V(e[0], False) == cy)
    elif e[3] == 'from':
        dx, dy = map(int, e[2].split(","))
        s.add(V(e[4]) + dx == V(e[0]))
        s.add(V(e[4], False) + dy == V(e[0], False))
    else:
        s.add((V(e[3]) + V(e[5])) / 2 == V(e[0]))
        s.add((V(e[3], False) + V(e[5], False)) / 2 == V(e[0], False))

s.check()
m = s.model()
print("Part 1: " + str(m.eval(V("SHOVEL"))) + "," + str(m.eval(V("SHOVEL", False))))
print("Part 2: " + str(m.eval(V("X"))) + "," + str(m.eval(V("X", False))))