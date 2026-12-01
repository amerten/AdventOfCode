from bisect import insort


t = 0
for line in open(0).read().splitlines():
    elems = line.split()
    goal = [1 if e == '#' else 0 for e in elems[0][1:-1]]
    buttons = elems[1:-1]
    to_visit = [[0, [0]*len(goal)]]
    visited = []
    while len(to_visit) > 0:
        n, g = to_visit.pop(0)
        if g == goal:
            break
        if g in visited:
            continue
        visited.append(g)
        for button in buttons:
            new_goal = g.copy()
            for b in map(int, button[1:-1].split(',')):
                new_goal[b] = (g[b] + 1) % 2
            insort(to_visit, [n+1, new_goal])
    t += n
print(t)