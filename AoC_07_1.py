from functools import cmp_to_key


class Kolo:
    def __init__(self, karty: str, sazka: str) -> None:
        self.sazka = int(sazka)
        self.karty = karty
        self.uroven = self.ZiskejUroven(karty)
    
    def ZiskejUroven(self, karty: str) ->int:
        dvojice = False
        for k in karty:
            x = karty.count(k)
            if(x >= 4):
                return x + 2
            if(x == 3):
                for kr in karty:
                    if(kr != k):
                        return 5 if karty.count(kr) == 2 else 4
            if(x == 2):
                dvojice = True
                for kr in karty:
                    if(kr != k):
                        x2 = karty.count(kr)
                        if(x2 == 3):
                            return 5
                        if(x2 == 2):
                            return 3
        return 2 if dvojice else 1
    
    def __str__(self) -> str:
        return f"{self.uroven}\t{self.karty}\t{self.sazka}"

slovnik = {
    "A": 13, 
    "K": 12, 
    "Q": 11, 
    "J": 10, 
    "T": 9, 
    "9": 8,
    "8": 7, 
    "7": 6, 
    "6": 5, 
    "5": 4, 
    "4": 3, 
    "3": 2,
    "2": 1
}

def Porovnej(k1: Kolo, k2: Kolo) ->int:
    if(k1.uroven != k2.uroven):
        return k1.uroven - k2.uroven
    for i in range(5):
        if(k1.karty[i] != k2.karty[i]):
            return slovnik[k1.karty[i]] - slovnik[k2.karty[i]]
    
    return 0

f = open("./AoC/input_07.txt")

kola = sorted([Kolo(*[cast.strip() for cast in radek.strip().split(" ") if cast.strip() != ""]) for radek in f.readlines() if radek.strip() != ""], key=cmp_to_key(Porovnej))
print(sum([(i+1)*kola[i].sazka for i in range(len(kola))]))