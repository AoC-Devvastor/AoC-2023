f = open("./AoC/input_01_2.txt", "r")

data = f.readlines()

#data = ["two1nine", "eightwothree", "abcone2threexyz", "xtwone3four", "4nineeightseven2", "zoneight234",  "7pqrstsixteen"]

cisla = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

soucet = 0

for radek in data:
    cislo = ""
    for i in range(len(radek)):
        if(radek[i].isdigit()):
            cislo += radek[i]
            break
        else:
            stop = False
            for c in cisla:
                if(radek[i:i+len(c)] == c):
                    cislo += str(cisla.index(c)+1)
                    stop = True
                    break
            if(stop):
                break
                    
    
    radek = radek[::-1]
    
    for i in range(len(radek)):
        if(radek[i].isdigit()):
            cislo += radek[i]
            break
        else:
            stop = False
            for c in cisla:
                if(radek[i:i+len(c)] == c[::-1]):
                    cislo += str(cisla.index(c)+1)
                    stop = True
                    break
            if(stop):
                break
    
    soucet += int(cislo)

print(soucet)