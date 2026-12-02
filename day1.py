from numpy import loadtxt
from os import getcwd

if __name__ == "__main__":
    ids = loadtxt(getcwd()+'\\Advent of Code 2026\\day1input.txt')

    dd = dict()
    for i in ids:
        if f"{float(i)}" in dd.keys():
            dd[f"{float(i)}"] += 1
            continue

        dd[f"{float(i)}"] = 1

    dd_sort = {k: v for k,v in sorted(dd.items(), key=lambda item: item[1])}

    extracted = list(dd_sort.keys())[-3:]   # most common
    extracted = list(dd_sort.keys())[:3]    # least common
    print(list(dd_sort.items())[:5])
    print(f"Answer = {extracted[0]} * {extracted[1]} * {extracted[2]} = {float(extracted[0])*float(extracted[1])*float(extracted[2])}")
    