f = open("./AoC/input_04.txt", "r")

data = [[[cislo.strip() for cislo in pulka.split(" ") if cislo != ""] for pulka in radek.split(":")[1].split("|")] for radek in f.readlines()]

vys = 0

navic = []
for radek in data:
    pocet = 0
    for cislo in radek[1]:
        if(cislo in radek[0]):
            pocet += 1
    if(pocet > -1):
        x = 1
        
        if(len(navic) <= 0):
            navic.append(0)
            
        x += navic.pop(0)

        vys += x
        
        for i in range(pocet):
            if(i >= len(navic)):
                navic.append(x)
            else:
                navic[i] += x
        
print(vys)