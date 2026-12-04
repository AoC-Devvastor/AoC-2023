import re

f = open("./AoC/input_02_1.txt", "r")

data = [[cast.strip() for cast in re.split(";|," , radek[radek.index(":")+1:])] for radek in f.readlines()]

vys = 0
for i in range(len(data)):
    spravne = True
    hodnoty = {
        "blue": [0],
        "red": [0],
        "green": [0]
    }
    for sracka in data[i]:
        x = sracka.split(" ")
        hodnoty[x[1]].append(int(x[0]))
    vys += max(hodnoty["blue"])*max(hodnoty["green"])*max(hodnoty["red"])

print(vys)