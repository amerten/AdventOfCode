import numpy as np


instructions = {}
locations = {}
for line in open(0).read().splitlines():
    e = line.split()
    if e[0] not in instructions:
        instructions[e[0]] = []
    instructions[e[0]].append(e[1:])


def where_is_the_shovel(location):
    ins = instructions[location]
    if location in locations:
        return locations[location]
    for instruction in ins:
        if instruction[1] == "at":
            locations[location] = list(map(int, instruction[2].split(",")))
        elif instruction[2] == "from":
            dx, dy = map(int, instruction[1].split(","))
            locations[location] =  np.array([dx, dy]) + np.array(where_is_the_shovel(instruction[3]))
        else:
            locations[location] = (np.array(where_is_the_shovel(instruction[2])) + np.array(where_is_the_shovel(instruction[4]))) // 2
    return where_is_the_shovel(location)


print("Part 1: " + ",".join(map(str, where_is_the_shovel("SHOVEL"))))
