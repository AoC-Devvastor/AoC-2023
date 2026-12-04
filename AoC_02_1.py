import re

f = open("./AoC/input_02_1.txt", "r")

data = [[cast.strip() for cast in re.split(";|," , radek[radek.index(":")+1:])] for radek in f.readlines()]

hodnoty = {
    "blue": 14,
    "red": 12,
    "green": 13
}

vys = 0
for i in range(len(data)):
    spravne = True
    for sracka in data[i]:
        x = sracka.split(" ")
        if(hodnoty[x[1]] < int(x[0])):
            spravne = False
            break
    if(spravne):
        vys += 1+i

print(vys)