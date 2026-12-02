s, s_i = "roygbv", 0
p, p_i = open(0).readline(), 0
colors = {}


def dist(c_i, n_i):
    if n_i > c_i:
        return n_i - c_i
    else:
        return len(s) - abs(n_i - c_i)


d = 0
while p_i < len(p) - 1:
    c = p[p_i]
    if c not in colors:
        colors[c] = 1
    else:
        colors[c] += 1
    n_i = s.index(c)
    d += dist(s_i, n_i)
    s_i = n_i
    p_i += 1

print("Part 1: " + str(d))

max_d, c_i = 0, 0
while True:
    max_c, max_d_tmp, n_i_tmp = '', 0, 0
    for c in s:
        n_i = s.index(c)
        if c in colors and colors[c] > 0 and dist(c_i, n_i) > max_d_tmp:
            max_c = c
            max_d_tmp = dist(c_i, n_i)
            n_i_tmp = n_i
    if max_c == '':
        break
    colors[max_c] -= 1
    max_d += max_d_tmp
    c_i = n_i_tmp

print("Part 2: " + str(max_d))