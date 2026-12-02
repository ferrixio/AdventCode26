from os import getcwd

pattern = 'roygbv'

def move(start:int, end:int) -> int:
    '''Returns the movement of the robot'''
    diff = end - start  # index difference
    if diff <= 0:
        return diff + len(pattern)
    return diff

def nextLetter(start:str, program:list) -> str:
    '''Return the next letter according to maximize the distance'''
    
    ch = start
    dist = 0
    for i in range(len(pattern)):
        if pattern[i] == start:
            continue
        
        d = move(pattern.index(start), i)
        if d > dist and pattern[i] in program:
            dist = d
            ch = pattern[i]

    return ch


walked = 0
wayp = 'r'  # starting waypoint
with open(getcwd()+'/AdventCode26/day2input.txt') as f:
    program = list(f.read())

    # first part: read and walk
    for p in program[:-1]:
        to_wayp = pattern.index(p)          # next waypoint index
        from_wayp = pattern.index(wayp)     # current waypoint index
        walked += move(start=from_wayp, end=to_wayp)
        wayp = p                            # update current waypoint

    print(f"(Standard) Traveled {walked}.")

    # second part: rearrange and maximize
    wayp = 'r'                              # reset starting waypoint
    walked = 0                              # reset walked distance
    while program[:-1]:
        if wayp in program:     # identical waypoint
            to_wayp = program.index(wayp)
            walked += len(pattern)
        else:                   # go to next waypoint
            next_w = nextLetter(wayp, program)
            walked += move(pattern.index(wayp), pattern.index(next_w))
            wayp = next_w
        program.pop(program.index(wayp))

    print(f"(Ordered) Traveled {walked}.")