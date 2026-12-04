f = open("./AoC/input_05.txt")

data = [[]]

def NajdiPredchozi(data, i, lok):
    starsiLokace = lok
    
    for skupina in data[i]:
        if lok >= skupina[0] and lok < skupina[0] + skupina[2]:
            starsiLokace = skupina[1] + lok - skupina[0] 
            break
    
    i -= 1
    if(i >= 0):
        return NajdiPredchozi(data, i, starsiLokace)
    else:
        return starsiLokace

[data[-1].append(x.strip()) if x.strip() != "" else data.append([]) for x in f.readlines()]

seedy = [int(cislo.strip()) for cislo in data[0][0].split(":")[1].split(" ") if cislo.strip() != ""]
data = [[[int(cislo.strip()) for cislo in radek[i].split(" ") if cislo.strip() != ""] for i in range(1, len(radek))] for radek in data[1:]]

def obsahujeSeed(seedy, seed):
    for i in range(0, len(seedy), 2):
        if(seed >= seedy[i] and seed < seedy[i] + seedy[i+1]):
            return True
    return False

#print(seedy)
seed = -1
i=-1
while(not obsahujeSeed(seedy, seed)):
    i += 1
    seed = NajdiPredchozi(data, len(data)-1,i)

print(i)