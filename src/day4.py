# Solution from pred found on Reddit or fuglede on Github
from os import getcwd
from itertools import count

with open(getcwd()+'/input/day4input.txt', 'r') as f:
    data = f.read().strip()

def num_instructions(word):
    return next(
        i for i in count(1) if all(len(set(word[j::i]) - {"?"}) <= 1 for j in range(i))
    )

# Part 1
print(sum(map(num_instructions, data.split("\n"))))

# Part 2
print(num_instructions(data.replace("\n", "")))