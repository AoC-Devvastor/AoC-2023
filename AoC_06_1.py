import math


f = open("./AoC/input_06.txt")

data = list(map(list, zip(*[[cast.strip() for cast in radek.split(" ") if cast.strip() != ""] for radek in f.readlines()])))[1:]

def NajdiCas(cas, dalka):
    sqrtD = math.sqrt(cas**2-4*dalka)
    x1 = (cas-sqrtD)/2
    x2 = (cas+sqrtD)/2
    return math.ceil(x2-1) - math.floor(x1+1)+1

vys = 1
for d in data:
    vys *= NajdiCas(int(d[0]), int(d[1]))

print(vys)