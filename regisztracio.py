def bekeres():
    print("I/A, B:")
    nev=input("\tNév: ")
    email=input("\tEmail cím: ")
    jelszo=input("\tJelszó: ")

    if len(jelszo)>=6:
        print("I/C:")
        print(f"\tSikeres regisztráció {nev} ({email})!")
    elif len(jelszo)==0:
        print("I/C:")
        print("\tSikertelen regisztráció (üres jelszó).")
    else:
        print("I/C:")
        print("\tSikertelen regisztráció (kevés karakter).")