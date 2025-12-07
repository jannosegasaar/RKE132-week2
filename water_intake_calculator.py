# Programm "Veejoomise kalkulaator"

klaasid = int(input("Mitu klaasi vett oled täna joonud? "))

joodud_ml = klaasid * 250
norm_ml = 2000
protsent = joodud_ml / norm_ml * 100

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
