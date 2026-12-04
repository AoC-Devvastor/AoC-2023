f = open("./AoC/input_09.txt")

radky = [list(map(int, radka.strip().split(" "))) for radka in f.readlines()]

def ZpracujRadek(radek):
    novyRadek = []
    for i in range(1, len(radek)):
        novyRadek.append(radek[i] - radek[i - 1])

    return novyRadek

def ZpracujSadu(radka):
    rady = [radka]
    while(any(r != 0 for r in rady[-1])):
        rady.append(ZpracujRadek(rady[-1]))
        
    for i in range(len(rady) - 1, 0, -1):
        rady[i-1].append(rady[i-1][-1] + rady[i][-1]) 
        
    return rady[0][-1]

print(sum([ZpracujSadu(radka) for radka in radky]))