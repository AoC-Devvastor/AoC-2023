f = open("./AoC/test03.txt")

def ZkusOkoli(data, i, j):
    if(j < 0 or len(data[0])-1 <= j):
        return False
    
    if(i  > 0 and data[i-1][j] != "." and not data[i-1][j].isdigit()):
        return True
    
    if(i  < len(data)-2 and data[i+1][j] != "." and not data[i+1][j].isdigit()):
        return True
    
    return False

data = [x.strip() for x in f.readlines()]
vys = 0
pocet = 0
validni = False
hleda = False
cislo = ""
for i in range(len(data)):
    delka = len(data[i])
    for j in range(len(data[i])):
        if(data[i][j].isdigit()):
            if(not hleda):
                validni = ZkusOkoli(data, i, j-1)
                if(j > 0):
                    validni = validni or (data[i][j-1]!="."and not data[i][j-1].isdigit())
                hleda = True
                
            if(hleda and not validni):
                validni = ZkusOkoli(data, i, j)
            
            cislo += data[i][j]               
        else:
            if(hleda):
                xy = data[i][j]
                #x = data[i][j+1]
                if(not validni):
                    validni = ZkusOkoli(data, i, j) or (j < len(data[i]) and data[i][j]!="."and not data[i][j].isdigit())
                if(validni):
                    if(int(cislo) >= 1000):
                        print(int(cislo))
                        pass
                    vys += int(cislo)
                    pocet += 1
                validni = False
                hleda = False
                cislo = ""
    
    if(hleda):
        if(validni):
            if(int(cislo) >= 1000):
                print(int(cislo))
                pass
            vys += int(cislo)
            pocet += 1
        validni = False
        hleda = False
        cislo = ""

print(pocet)
print(vys)
            