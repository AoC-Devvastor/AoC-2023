from collections import defaultdict

class Kruh:
    def __init__(self, body: list[tuple[int, int]]) -> None:
        self.minX = self.maxX = body[0][0]
        self.minY = self.maxY = body[0][1]
        
        self.body = defaultdict(list[tuple[int, tuple[int, int]]])
        self.origo = []
        
        for i, b in enumerate(body):
            self.body[b[0]].append((i, b))
            self.origo.append(b)
            
            if(b[0] < self.minX):
                self.minX = b[0]
            elif(b[0] > self.maxX):
                self.maxX = b[0]
                
            if(b[1] < self.minY):
                self.minY = b[1]
            elif(b[1] > self.maxY):
                self.maxY = b[1]
    
    def Obsahuje(self, bod: tuple[int, int]):
        for i, bodik in self.body[bod[0]]:
            if(bodik == bod):
                return True
            
        return False
    
    def JeVKruhu(self, radky: list[str], bod: tuple[int, int]):        
        if(bod[0] < self.minX or bod[0] > self.maxX or bod[1] < self.minY or bod[1] > self.maxY):
            return False
        
        
        zdi = 0
        pulky = 0
        
        for i, souradnice in self.body[bod[0]]:
            znak = radky[souradnice[0]][souradnice[1]]
            if(self.origo[i][1] > bod[1] and znak != "-"):
                    if(znak == "|"):
                        zdi += 1
                    elif(znak in ["L", "J"]):
                        x = 1
                        hleda = True
                        while(hleda):
                            if(self.origo[i-x][0] != self.origo[i][0]):
                                break
                            elif(radky[self.origo[i-x][0]][self.origo[i-x][1]] in ["L", "J"]):
                                zdi += 1
                                hleda = False
                            elif(radky[self.origo[i-x][0]][self.origo[i-x][1]] != "-"):
                                pulky += 1
                                hleda = False
                            
                            x += 1
                        else:
                            continue
                        
                        x = 1
                        while(hleda):
                            if(radky[self.origo[(i+x)%len(self.origo)][0]][self.origo[(i+x)%len(self.origo)][1]] in ["L", "J"]):
                                zdi += 1
                                hleda = False
                            elif(radky[self.origo[(i+x)%len(self.origo)][0]][self.origo[(i+x)%len(self.origo)][1]] != "-"):
                                pulky += 1
                                hleda = False
                            
                            x += 1
                        else:
                            continue
                                                    
                    elif(znak in ["F", "7"]):
                        x = 1
                        hleda = True
                        while(hleda):
                            if(self.origo[i-x][0] != self.origo[i][0]):
                                break
                            elif(radky[self.origo[i-x][0]][self.origo[i-x][1]] in ["F", "7"]):
                                zdi += 1
                                hleda = False
                            elif(radky[self.origo[i-x][0]][self.origo[i-x][1]] != "-"):
                                pulky += 1
                                hleda = False
                            
                            x += 1
                        else:
                            continue
                        
                        x = 1
                        while(hleda):
                            if(radky[self.origo[(i+x)%len(self.origo)][0]][self.origo[(i+x)%len(self.origo)][1]] in ["F", "7"]):
                                zdi += 1
                                hleda = False
                            elif(radky[self.origo[(i+x)%len(self.origo)][0]][self.origo[(i+x)%len(self.origo)][1]] != "-"):
                                pulky += 1
                                hleda = False
                            
                            x += 1
                        else:
                            continue
        
        zdi += pulky/2
        ano = zdi%2 != 0
        if(bod[0] == 57 and ano):
            print()
        return ano
        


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

def FungujeKam(radky: list[str], kam: tuple[int, int]):
    return kam[0] >= 0 and kam[1] >= 0 and kam[0] < len(radky) and kam[1] < len(radky[0])

def ProjdiKruh(radky: list[str], pozice: tuple[int, int], ted: str):
    trasa = [pozice]
    
    pohyb1, pohyb2 = slovnik[ted]
    kam1 = Secti(pozice, pohyb1)
    kam2 = Secti(pozice, pohyb2)
    
    if(not FungujeKam(radky, kam1)):
        return -1, None
    
    if(not FungujeKam(radky, kam2)):
        return -1, None
    
    pozice1 = pozice2 = pozice
    ted1 = ted2 = ted
    
    muze1, pohyb1 = MuzeJit(ted1, radky[kam1[0]][kam1[1]], pohyb1)
    muze2, pohyb2 = MuzeJit(ted2, radky[kam2[0]][kam2[1]], pohyb2)
    
    if(not(muze1 and muze2)):
        return -1, None
    
    pozice1, pozice2 = kam1, kam2
    
    trasa.append(pozice1)
    trasa.insert(0, pozice2)
    
    ted1, ted2 = radky[pozice1[0]][pozice1[1]], radky[pozice2[0]][pozice2[1]]
    
    kam1 = Secti(pozice1, pohyb1)
    kam2 = Secti(pozice2, pohyb2)
    
    
    i = 1
    while(pozice1 != pozice2):
        i += 1
        
        if(not FungujeKam(radky, kam1)):
            return -1, None
        muze1, pohyb1 = MuzeJit(ted1, radky[kam1[0]][kam1[1]], pohyb1)
        if(not muze1):
            return -1, None
        
        pozice1 = kam1
        trasa.append(pozice1)
        ted1 = radky[pozice1[0]][pozice1[1]]
        kam1 = Secti(pozice1, pohyb1)
        
        if(pozice1 == pozice2):
            break
        
        if(not FungujeKam(radky, kam2)):
            return -1, None
        muze2, pohyb2 = MuzeJit(ted2, radky[kam2[0]][kam2[1]], pohyb2)
        
        if(not muze2):
            return -1, None
        
        pozice2 = kam2
        trasa.insert(0, pozice2)
        ted2 = radky[pozice2[0]][pozice2[1]]
        kam2 = Secti(pozice2, pohyb2)
        
    return (i, trasa[:-1])

def NajdiKruh(radky: list[str], pozice: tuple[int, int]):
    kruhy = []
    for k in slovnik.keys():
        x = ProjdiKruh(radky, pozice, k)
        g = tuple(k)
        kruhy.append(x + g)
    
    hlavniKruh = max(kruhy)
    radky[pozice[0]] = radky[pozice[0]].replace("S", hlavniKruh[2])
    return hlavniKruh[1]


f = open("./AoC/test10.txt", "r", encoding="utf8")

radky = [radek.strip().replace("┌", "F").replace("┐", "7" ).replace("└", "L" ).replace("┘", "J") for radek in f.readlines()]


pozice = (0, 0)

for i in range(len(radky)):
    for j in range(len(radky[i])):
        if(radky[i][j] == "S"):
            pozice = (i, j)
            break
    else:
        continue
    break

hlavniOkruh = Kruh(NajdiKruh(radky, pozice))
dalsiKruhy: list[Kruh] = []
uvnitr = []
for i in range(len(radky)):
    for j in range(len(radky[i])):
        if(radky[i][j] is "." or radky[i][j] == "▀" or radky[i][j] == "I"):
            if(hlavniOkruh.JeVKruhu(radky, (i,j))):
                    uvnitr.append((i,j))
                    radky[i] = radky[i][:j] +"▀"+ radky[i][j+1:]
        elif(not hlavniOkruh.Obsahuje((i,j))):
                    radky[i] = radky[i][:j] +"0"+ radky[i][j+1:]
        """
        else:
            for kruh in dalsiKruhy:
                if(kruh.Obsahuje((i,j))):
                    break
            else:
                if(not hlavniOkruh.Obsahuje((i,j))):
                    dalsiKruh = NajdiKruh(radky, (i,j))
                    if(dalsiKruh is not None):
                        dalsiKruhy.append(Kruh(dalsiKruh))
        """

[print(str(i) + "\t" + r.replace("F", "┌").replace("7","┐" ).replace("L","└" ).replace("J", "┘")) for i, r in enumerate(radky)]
print()
#print(radky[57].replace("F", "┌").replace("7","┐" ).replace("L","└" ).replace("J", "┘"))
print(len(uvnitr))