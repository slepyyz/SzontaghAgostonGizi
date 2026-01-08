import random

def sorozat():
    print("II/A, B, C:")
    szamok=[]
    i=0
    while i<5:
        rnd=random.randint(1,10)
        szamok.append(rnd)
        if i==4:
            print(rnd)
        elif i==0:
            print(f"\t{rnd}", end="!")
        else:
            print(f"{rnd}", end="!")
        i+=1
    return szamok

def nagyobb(szamok):
    i=1
    nagyobb=0
    print("II/D, E:")
    while i<len(szamok)-1:
        if szamok[i]<szamok[i+1]:
            nagyobb+=1
        i+=1
    return nagyobb

def konzol_kiir(nagyobb):
    print(f"\tNagyobb számok száma: {nagyobb}.")

def fajlba_ir(nagyobb):
    file=open("vegeredmeny.txt", "w", encoding="UTF-8")
    file.write(f"II/F:\n\tNagyobb számok száma: {nagyobb}.")