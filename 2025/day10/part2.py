import itertools
import sys


def possible_presses(max_presses, sizes, target):
    ranges = [range(m + 1) for m in max_presses]
    for c in itertools.product(*ranges):
        if sum([c[i] * sizes[i] for i in range(len(c))]) == target:
            yield list(c)


t = 0
for line in open(0).read().splitlines():
    elems = line.split()
    goal = [int(e) for e in elems[-1][1:-1].split(',')]
    buttons = [list(map(int, b[1:-1].split(','))) for b in elems[1:-1]]
    sizes = [len(x) for x in buttons]
    nb_max_presses = []
    for b in buttons:
        nb_max_presses.append(min(goal[i] for i in b))
    best = sys.maxsize
    for l in possible_presses(nb_max_presses, sizes, sum(goal)):
        jolt = [0] * len(goal)
        for i in range(len(l)):
            for b in buttons[i]:
                jolt[b] += l[i]
        if jolt == goal:
            best = min(best, sum(l))
    t += best
print(t)