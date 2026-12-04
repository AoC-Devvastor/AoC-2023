f = open("./AoC/input_03.txt")

data = [x.strip() for x in f.readlines()]

#86606729
#86430399


def NajdiCislo(data, i, j):
    cislo = ""
    puvodniJ = j
    while(j >= 0 and data[i][j].isdigit()):
        cislo = data[i][j] + cislo
        j -= 1
    
    souradnice = (i,j)
    j = puvodniJ + 1
    
    while(j < len(data[i]) and data[i][j].isdigit()):
        cislo += data[i][j]
        j += 1
    
    if(cislo != ""):
        return (souradnice, int(cislo))
    else:
        return None

def ProjdiOkoli(data, i, j):
    cisla = []
    
    for a in range(max(i-1, 0), min(i +2, len(data))):
        for b in range(max(j-1, 0), min(j +2, len(data[0]))):
            if(data[a][b].isdigit()):
                cislo = NajdiCislo(data, a, b)
                if(cislo is not None and cislo not in cisla):
                    cisla.append(cislo)
    
    if(len(cisla) == 2):
        return cisla[0][1] * cisla[1][1]
    else:
        return 0


vys = 0

for i in range(len(data)):
    for j in range(len(data[i])):
        if(data[i][j] == "*"):
            vys += ProjdiOkoli(data, i, j)

print(vys)