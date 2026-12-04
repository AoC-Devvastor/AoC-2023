print((1,2)+(3,4))
f = open("./AoC/input_10.txt", "r")

radky = [radek.strip() for radek in f.readlines()]

pozice = (0, 0)

for i in range(len(radky)):
    for j in range(len(radky[i])):
        if(radky[i][j] == "S"):
            pozice = (i, j)
            break
    else:
        continue
    break

slovnik = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
    "7": [(0, -1) ,(1, 0)],
    "F": [(0, 1), (1, 0)]
}

def Secti(t1: tuple[int, int], t2: tuple[int, int]) -> tuple[int, int]:
    return (t1[0] + t2[0], t1[1] + t2[1])

def Odecti(t1: tuple[int, int], t2: tuple[int, int]) -> tuple[int, int]:
    return (t1[0] - t2[0], t1[1] - t2[1])

def Index(list: list[any], i: any):
    try:
        return list.index(i)
    except:
        return -1

def MuzeJit(odkudS: str, kamS: str, pohyb: tuple[int, int] ) -> tuple[bool, int]:
        if(kamS not in slovnik.keys()):
            return False, None
        
        for znak, smer in slovnik.items():
            if(znak == odkudS):
                if(Index(smer, pohyb) == -1):
                    return False, None
                
                pohyb = (-pohyb[0], -pohyb[1])
                novyPohyb = Index(slovnik[kamS], pohyb)
                if(novyPohyb == -1):
                    return False, None
                
                return True, slovnik[kamS][1 - novyPohyb]
        
        print("ahoj")

def ProjdiKruh(radky: list[str], pozice: tuple[int, int], ted: str):
    pohyb1, pohyb2 = slovnik[ted]
    kam1 = Secti(pozice, pohyb1)
    kam2 = Secti(pozice, pohyb2)
    
    pozice1 = pozice2 = pozice
    ted1 = ted2 = ted
    
    muze1, pohyb1 = MuzeJit(ted1, radky[kam1[0]][kam1[1]], pohyb1)
    muze2, pohyb2 = MuzeJit(ted2, radky[kam2[0]][kam2[1]], pohyb2)
    
    if(not(muze1 and muze2)):
        return -1
    
    pozice1, pozice2 = kam1, kam2
    ted1, ted2 = radky[pozice1[0]][pozice1[1]], radky[pozice2[0]][pozice2[1]]
    
    kam1 = Secti(pozice1, pohyb1)
    kam2 = Secti(pozice2, pohyb2)
    
    i = 1
    while(pozice1 != pozice2):
        i += 1
        muze1, pohyb1 = MuzeJit(ted1, radky[kam1[0]][kam1[1]], pohyb1)
        if(not muze1):
            return -1
        
        pozice1 = kam1
        ted1 = radky[pozice1[0]][pozice1[1]]
        kam1 = Secti(pozice1, pohyb1)
        
        if(pozice1 == pozice2):
            break
        
        muze2, pohyb2 = MuzeJit(ted2, radky[kam2[0]][kam2[1]], pohyb2)
        
        if(not muze2):
            return -1
        
        pozice2 = kam2
        ted2 = radky[pozice2[0]][pozice2[1]]
        kam2 = Secti(pozice2, pohyb2)
        
    return i
    #while()

def NajdiKruh(radky: list[str], pozice: tuple[int, int]):
    kruhy = []
    for k in slovnik.keys():
        kruhy.append(ProjdiKruh(radky, pozice, k))
    
    print(max(kruhy))
    
NajdiKruh(radky, pozice)