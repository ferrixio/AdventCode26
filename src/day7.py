# Find the shovel
from os import getcwd

def parseCoordinate(istr:str) -> tuple[int]:
    d = istr.split(',')
    return int(d[0]), int(d[1])


def getCoordinates(point, instructions, known):
    if point in known:
        return known[point]

    if point not in instructions:
        raise ValueError(f"Impossibile determinare le coordinate di {point}")

    # Retrieve the instruction and its type
    rule = instructions[point]
    rule_type = rule[0]

    # Absolute coordinates
    if rule_type == "at":
        x, y = rule[1], rule[2]

    # Relative coordinates
    elif rule_type == "from":
        reference = rule[1]
        dx, dy = rule[2], rule[3]
        px, py = getCoordinates(reference, instructions, known)

        x = px + dx
        y = py + dy

    # Middle point
    elif rule_type == "between":
        p1 = rule[1]
        p2 = rule[2]
        x1, y1 = getCoordinates(p1, instructions, known)
        x2, y2 = getCoordinates(p2, instructions, known)

        x = (x1 + x2) / 2
        y = (y1 + y2) / 2

    else:
        raise ValueError(f"Tipo di istruzione sconosciuto: {rule_type}")

    known[point] = (x, y)       # Save coordinates
    return known[point]


with open(getcwd()+'/input/day7input.txt', 'r') as f:
    directions = f.read().split('\n')

    # Convert the instructions to dictionary
    dir_dict = dict()
    for d in directions:
        dd = d.split()
        if 'at' in d:
            pp = parseCoordinate(dd[-1])
            dir_dict[dd[0]] = ('at', pp[0], pp[1])
        elif 'from' in d:
            pp = parseCoordinate(dd[2])
            dir_dict[dd[0]] = ('from', dd[-1], pp[0], pp[1])
        elif 'between' in d:
            dir_dict[dd[0]] = ('between', dd[-1], dd[-3])

    # Get all 'is at' points
    KNOWN = {}
    for point,rule in dir_dict.items():
        if rule[0] == 'at':
            KNOWN[point] = (rule[1],rule[2])


    shovel_coord = getCoordinates("SHOVEL", dir_dict, KNOWN)
    print(shovel_coord)

    # TODO: la parte due pare avere un problema con le definizioni == LINEAR SYSTEM
