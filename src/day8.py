# Pass password word challenge
seed = 'cthspkfg'
start = 1402 #+ 100000000000000
length = 16

seed = 'abcde'
start = 60 #+ 100000000000000
length = 8

N = 1
while len(seed) < start+length:
    seed += seed[N-1:N-1+N][::-1]
    N += 1

p = seed[start-1:start-1+length]
print(f"Pass password word: {p}", len(p), 'dceacbed')
