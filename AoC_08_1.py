f = open("./AoC/input_08.txt")

data = [radka.strip() for radka in f.readlines() if radka.strip() != ""]

smery = data[0]

mapa = {}
for radek in data[1:]:
    x = radek[:-1].split(" = ")
    mapa[x[0]] = x[1][1:].split(", ")

aktualne = "AAA"
kroky = 0
i = 0
while(True):
    aktualne = mapa[aktualne][0 if smery[i] == "L" else 1]
    kroky += 1
    if(aktualne == "ZZZ"):
        break
    i += 1
    if(i >= len(smery)):
        i = 0

print(kroky)