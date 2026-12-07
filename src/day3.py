# Solution from 4HbQ found on Reddit
from os import getcwd

T = {(x,y) for x,r in enumerate(open(getcwd()+'/input/day3input.txt', 'r'))
           for y,c in enumerate(r) if c == '#'}
S = [ a==c for a,b in T for c,d in T-{(a,b)} 
        if {(a+d-b,b+a-c), (c+d-b,d+a-c)}<T]

print(sum(S)//2, len(S)//4)