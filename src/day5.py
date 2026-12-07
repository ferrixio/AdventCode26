# Return the sum of all possible numbers reachable with 3 button presses
buttons = ['*8', '8', 'oct', '/2', '*9', '1->9', '0->9', 'bksp', '2']

'''Rules:
[A]     = appende A al display (0 viene sostituito da A)
[*A]    = moltiplica per A
[/A]    = divide per A rounded down (fa la divisione intera in sostanza)
[A->B]  = sostituisce tutte le A con B
[oct]   = cambia la rappresentazione in octal
[bksp]  = rimuove la cifra più a destra (se len=1 diventa 0)

Parte 1: puoi premere al massimo 3 bottoni
Parte 2: puoi premere n bottoni, ma se len(n) > 4 non succede nulla
'''

def premi(combination) -> str:
    n_str = '0'
    for instruction in combination:
        if len(n_str) >= 4:                     # extra per parte 2
            continue

        if instruction in ('2','8'):            # appendi numero
            if n_str == '0':
                n_str = instruction
                continue
            n_str += instruction

        elif instruction in ('*8','*9'):        # moltiplicazione
            molt = int(instruction[1])
            n_str = str(molt*int(n_str))

        elif instruction == '/2':               # divisione
            n_str = str(int(n_str)//2)

        elif instruction == 'oct':              # conversione oct
            n_str = oct(int(n_str))[2:]
            
        elif instruction in ('1->9', '0->9'):   # sostituzione
            n_str = n_str.replace(instruction[0],instruction[-1])   # replace NON è inplace...

        elif instruction == 'bksp':
            if len(n_str) == 1:
                n_str = '0'
                continue
            n_str = n_str[:-1]

    return n_str

# Part 1
from itertools import product

numeri = []
for k in (1,2,3):
    for c in list(product(buttons, repeat=k)):
        numeri.append(int(premi(c)))

print(f"Sum numbers = {sum(set(numeri))}")


# Part 2
numeri = []
k = 0
prev = 0
while True:
    k += 1
    numeri.extend(
        (int(premi(c)) for c in list(product(buttons, repeat=k)) if int(premi(c)) not in numeri)
        )
    nset = set(numeri)
    print(f"k = {k} > Sum = {sum(nset)} | len = {len(nset)}")
    if sum(nset) == prev:
        break

    prev = sum(nset)
