f = open("./AoC/input_04.txt", "r")

data = [[[cislo.strip() for cislo in pulka.split(" ") if cislo != ""] for pulka in radek.split(":")[1].split("|")] for radek in f.readlines()]

vys = 0

for radek in data:
    pocet = -1
    for cislo in radek[1]:
        if(cislo in radek[0]):
            pocet += 1
    if(pocet > -1):
        vys += 2 ** pocet

print(vys)