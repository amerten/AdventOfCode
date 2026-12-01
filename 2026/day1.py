d = {}
for n in open(0).read().splitlines():
    d[int(n)] = 1 if int(n) not in d else d[int(n)] + 1
t1, t2 = 1, 1
for k, v in sorted(d.items(), key=lambda i: i[1], reverse=True)[:3]:
    t1 *= k
for k, v in sorted(d.items(), key=lambda i: i[1], reverse=False)[:3]:
    t2 *= k
print("Part1: " + str(t1))
print("Part2: " + str(t2))