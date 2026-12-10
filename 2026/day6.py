connections = {}


def is_corner(id):
    return len(connections[id]) == 2


def is_border(id):
    return len(connections[id]) <= 3


for line in open(0).read().splitlines():
    id, ids = line.split('-')
    if id not in connections:
        connections[id] = []
    for id_tar in ids.split(','):
        if id_tar not in connections:
            connections[id_tar] = []
        connections[id].append(id_tar)
        connections[id_tar].append(id)
grid = []
placed = {}
for id in connections:
    if is_corner(id):
        break

first_line = [id]
placed[id] = (0, 0)
while True:
    corner_reached = False
    for next_id in connections[id]:
        if next_id != id and is_border(next_id) and next_id not in placed:
            placed[next_id] = (len(first_line), 0)
            first_line.append(next_id)
            if is_corner(next_id):
                corner_reached = True
            break
    if corner_reached:
        break
    id = next_id

grid.append(first_line)
for r in range(1, len(first_line)):
    next_line = []
    for c in range(len(first_line)):
        for next_id in connections[grid[r - 1][c]]:
            if next_id not in placed:
                next_line.append(next_id)
                placed[next_id] = (c, -r)
    grid.append(next_line)

print("Part 1: " + str(grid[len(grid)//2][len(grid)//2]))

c1, c2, c3, c2026 = placed["1"], placed["2"], placed["3"], placed["2026"]
mx, my = len(grid) // 2, -len(grid) // 2
for _ in range(4):
    dx, dy = 47 - c1[0], 30 - c1[1]
    if c2[0] + dx == 29 and c2[1] + dy == 59 and c3[0] + dx == 56 and c3[1] + dy == 35:
        print("Part 2: " + str(c2026[0] + dx) + "," + str(c2026[1] + dy))
        break
    c1 = (mx - (c1[1] - my), my + (c1[0] - mx))
    c2 = (mx - (c2[1] - my), my + (c2[0] - mx))
    c3 = (mx - (c3[1] - my), my + (c3[0] - mx))
    c2026 = (mx - (c2026[1] - my), my + (c2026[0] - mx))

c1 = (c1[0], (-c1[1] + abs(my)) + my)
c2 = (c2[0], (-c2[1] + abs(my)) + my)
c3 = (c3[0], (-c3[1] + abs(my)) + my)
c2026 = (c2026[0], (-c2026[1] + abs(my)) + my)

for _ in range(4):
    dx, dy = 47 - c1[0], 30 - c1[1]
    if c2[0] + dx == 29 and c2[1] + dy == 59 and c3[0] + dx == 56 and c3[1] + dy == 35:
        print("Part 2: " + str(c2026[0] + dx) + "," + str(c2026[1] + dy))
        break
    c1 = (mx - (c1[1] - my), my + (c1[0] - mx))
    c2 = (mx - (c2[1] - my), my + (c2[0] - mx))
    c3 = (mx - (c3[1] - my), my + (c3[0] - mx))
    c2026 = (mx - (c2026[1] - my), my + (c2026[0] - mx))
