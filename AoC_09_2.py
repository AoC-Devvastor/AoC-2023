f = open("./AoC/input_09.txt")

radky = [list(map(int, radka.strip().split(" "))) for radka in f.readlines()]

def ZpracujRadek(radek):
    novyRadek = []
    for i in range(1, len(radek)):
        novyRadek.append(radek[i] - radek[i - 1])

    return novyRadek

def ZpracujSadu(radka) -> list[list[int]]:
    rady = [radka]
    while(any(r != 0 for r in rady[-1])):
        rady.append(ZpracujRadek(rady[-1]))
        
    for i in range(len(rady) - 1, 0, -1):
        rady[i-1].append(rady[i-1][-1] + rady[i][-1]) 

    return rady

def ReverzniSadu(sada):
    novaSada = ZpracujSadu(sada)[::-1]
    for i in range(1, len(novaSada)):
        novaSada[i].insert(0, novaSada[i][0] - novaSada[i - 1][0])
    return novaSada[-1][0]

#print([ReverzniSadu(radka) for radka in radky])
print(sum([ReverzniSadu(radka) for radka in radky]))