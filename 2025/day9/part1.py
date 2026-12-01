coord = [list(map(int, x.split(','))) for x in open(0).read().splitlines()]
t = 0
for i in range(len(coord) - 1):
    for j in range(i + 1, len(coord)):
        dx, dy = abs(coord[i][0] - coord[j][0]) + 1, abs(coord[i][1] - coord[j][1]) + 1
        t = max(t, dx * dy)
print(t)