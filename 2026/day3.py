forest = open(0).read().splitlines()
t = 0
for y, line in enumerate(forest):
    for i, c in enumerate(line):
        if c == '#':
            for j in range(i + 1, len(line)):
                if y + j - i >= len(forest):
                    break
                if line[j] == '#':
                    t += (forest[y + j - i][i] == '#' and forest[y + j - i][j] == '#')
print(t)

for y, line in enumerate(forest):
    for x, c in enumerate(line):
        if c == '.':
            continue
        for j in range(y + 1, len(forest)):
            for i in range(x + 1, len(forest[j])):
                if forest[j][i] == '.':
                    continue
                dx, dy = i - x, j - y
                if x - dy >= 0 and y + dx < len(forest) and y + dx + dy < len(forest):
                    t += (forest[y + dx][x - dy] == '#' and forest[y + dx + dy][x + dx - dy] == '#')
print(t)
