import code

numpad = {
    '7': (0, 0), '8': (0, 1), '9': (0, 2),
    '4': (1, 0), '5': (1, 1), '6': (1, 2),
    '1': (2, 0), '2': (2, 1), '3': (2, 2),
    '0': (3, 1), 'A': (3, 2)
}

num_paths = {
    'A': {
        'A' : 'A',
        '^': '<A',
        '>': 'vA',
        'v': '<vA',
        '<': 'v<<A'
    },
    '^': {
        '^' : 'A',
        'A': '>A',
        '>': 'v>A',
        'v': 'vA',
        '<': 'v<A'
    },
    '>': {
        '>' : 'A',
        'A': '^A',
        '^': '<^A',
        'v': '<A',
        '<': '<<A'
    },
    '<': {
        '<': 'A',
        'A': '>>^A',
        '^': '>^A',
        'v': '>A',
        '>': '>>A'
    },
    'v': {
        'v': 'A',
        'A': '^>A',
        '^': '^A',
        '<': '<A',
        '>': '>A'
    }
}


def numpad_path(start, end):
    rs, cs, re, ce = *numpad[start], *numpad[end]
    dr = ('v' if rs < re else '^' if rs > re else '') * abs(rs - re)
    dc = ('<' if cs > ce else '>' if cs < ce else '') * abs(cs - ce)
    path = ''
    if dr == '' or dc == '':
        path += (dr + dc + 'A')
    else:
        if rs == 3 and ce == 0:
            path += (dr + dc + 'A')
        elif cs == 0 and re == 3:
            path += (dc + dr + 'A')
        else:
            if dc == '<' or dr == '^':
                path += (dc + dr + 'A')
            else:
                path += (dr + dc + 'A')
    return path


def code_path(code):
    code = 'A' + code
    path = ''
    while len(code) > 1:
        path += numpad_path(code[0], code[1])
        code = code[1:]
    return path


def robot_path(code):
    code = 'A' + code
    path = ''
    while len(code) > 1:
        path += num_paths[code[0]][code[1]]
        code = code[1:]
    return path


def bfs(code):
    p = code_path(code)
    for _ in range(25):
        p = robot_path(p)
    return p


def complexity(code):
    return len(bfs(code)) * int(code[:-1])


print(sum(list(map(complexity, open(0).read().splitlines()))))