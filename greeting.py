# Programm "Tervitus"

nimi = input("Sisesta oma perekonnanimi: ")
sugu = input("Sisesta oma sugu (m või n): ")

if sugu == "m":
    print("Tere, härra " + nimi + "!")
elif sugu == "n":
    print("Tere, proua " + nimi + "!")
else:
    print("Tere tulemast, " + nimi + "! (sugu ei olegi tähtis).")
