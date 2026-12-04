f = open("./AoC/input_08.txt")

data = [radka.strip() for radka in f.readlines() if radka.strip() != ""]

smery = data[0]

mapa = {}
aktualne = []
for radek in data[1:]:
    x = radek[:-1].split(" = ")
    mapa[x[0]] = x[1][1:].split(", ")
    if(x[0][-1] == "A"):
        aktualne.append(x[0])

l = len(smery)
kroky = []
for k in range(len(aktualne)):
    kroky.append(0)
    i = 0
    while(True):
        aktualne[k] = mapa[aktualne[k]][0 if smery[i] == "L" else 1]
        kroky[k] += 1
        if(aktualne[k][-1] == "Z"):
            break
        i += 1
        if(i >= len(smery)):
            i = 0
    #kroky[k] /= 263

def RozlozCislo(cislo: int) -> list[int]:
    delitele = []
    i = 2
    while(cislo > 1):
        if(cislo % i == 0):
            delitele.append(i)
            cislo /= i
            continue
        
        i += 1
    return delitele

def NejmensiSpolNasobek(*cisla):
    if(len(cisla) == 0 or 0 in cisla):
        return 0
    
    delitele:list[list[int]] = []
    for c in cisla:
        delitele.append(RozlozCislo(c))
    
    vysCislice = {}
    cislice = set().union(*delitele)
    for cislo in cislice:
        for delitel in delitele:
            if(vysCislice.get(cislo, 0) < delitel.count(cislo)):
                vysCislice[cislo] = delitel.count(cislo)
    
    vys = 1
    for k,v in vysCislice.items():
        vys *= k ** v
    return vys

print(NejmensiSpolNasobek(*kroky))