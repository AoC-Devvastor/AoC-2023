f = open("./AoC/input_05.txt")

data = [[]]

def NajdiSouradnice(data, i, seed):
    if(i == 0):
        x = 0
    
    novySeed = seed
    
    for skupina in data[i]:
        if seed >= skupina[1] and seed < skupina[1] + skupina[2]:
            novySeed = skupina[0] + seed - skupina[1] 
            break
    
    i += 1
    if(i < len(data)):
        return NajdiSouradnice(data, i, novySeed)
    else:
        return novySeed

[data[-1].append(x.strip()) if x.strip() != "" else data.append([]) for x in f.readlines() ]

seedy = [int(cislo.strip()) for cislo in data[0][0].split(":")[1].split(" ") if cislo.strip() != ""]
data = [[[int(cislo.strip()) for cislo in radek[i].split(" ") if cislo.strip() != ""] for i in range(1, len(radek))] for radek in data[1:]]

#print(seedy)
se = set([s for  i in range(0, len(seedy), 2) for s in range(seedy[i], seedy[i]+seedy[i + 1])])
print(len(set))
print(min([NajdiSouradnice(data, 0, s) for s in se] ))