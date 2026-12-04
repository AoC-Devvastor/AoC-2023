print((3 < 5) != (3 < 9))

f = open("./AoC/input_11.txt", "r", encoding="utf8")

radky = [radek.strip() for radek in f.readlines()]

radkyP = list(range(len(radky)))
sloupceP = [0 for i in range(len(radky[0]))]

body = []

def DelkaNavic(bod1: tuple[int, int], bod2: tuple[int, int], radkyP: list[int], sloupceP: list[int], stari: int):
    jedouR = True
    jedouS = True
    
    i = 0
    
    delka = 0
    
    while(jedouR or jedouS):
        if(i >= len(radkyP)):
            jedouR = False
            
        if(jedouR):
            if(radkyP[i] > bod1[0] and radkyP[i] > bod2[0]):
                jedouR = False
            elif((radkyP[i] < bod1[0]) != (radkyP[i] < bod2[0])):
                delka += 1
            
        if(i >= len(sloupceP)):
            jedouS = False
        
        if(jedouS):
            if(sloupceP[i] > bod1[1] and sloupceP[i] > bod2[1]):
                jedouS = False
            elif((sloupceP[i] < bod1[1]) != (sloupceP[i] < bod2[1])):
                delka += 1
        
        i += 1
    
    return delka * (stari - 1)

for i in range(len(radky)-1, -1, -1):
    prazdnyR = True
    for j in range(len(radky[i])-1, -1, -1):
        if(radky[i][j] == "#"):
            prazdnyR = False
            sloupceP[j] += 1
            body.append((i,j))
    if(not prazdnyR):
        radkyP.pop(i)

for i in range(len(sloupceP) - 1, -1, -1):
    if(sloupceP[i] > 0):
        sloupceP.pop(i)
    else:
        sloupceP[i] = i

celkem = 0

for i in range(len(body)):
    for j in range(i+1, len(body)):
        delka = abs(body[i][0] - body[j][0]) + abs(body[i][1] - body[j][1])
        delka += DelkaNavic(body[i], body[j], radkyP, sloupceP, 1000000)
        celkem += delka
        
#[print(f"{k}\t{v}") for k, v in celkem.items()]
#print(len(celkem))
print(celkem)