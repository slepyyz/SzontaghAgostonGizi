from Megrendelok import Megrendelok

def beolvasas():
    file=open("megrendelok.txt", "r", encoding="UTF-8")
    file.readline()
    sorok=file.readlines()
    file.close
    megrendelok=[]
    print("III/A, B:")
    for sor in sorok:
        stripsor=sor.strip().split("$")
        megrendelopeldanyok=Megrendelok(stripsor[0],stripsor[1],stripsor[2])
        megrendelok.append(megrendelopeldanyok)
    print(f"\tA megrendelések száma: {len(megrendelok)}.")
    return megrendelok

def krumplifej(megrendelok):
    print("III/C:")
    krumplifej=0
    for megrendelo in megrendelok:
        if megrendelo.email=="krumplifej@citromail.hu":
            krumplifej+=1
    print(f"\tA „krumplifej@citromail.hu”  címhez tartozó megrendelések száma: {krumplifej}.")

def legutolso(megrendelok):
    print("III/D:")
    jelenlegi=0
    legnagyobb=0
    nagyemail=""
    for megrendelo in megrendelok:
        jelenlegi=megrendelo.szam
        if jelenlegi>legnagyobb:
            legnagyobb=jelenlegi
            nagyemail=megrendelo.email
    print(f"\tA legutolsó rendeléshez tartozó email cím: {nagyemail}")