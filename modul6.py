# UPPGIFTER


# 1. Gör en lista med namn och skriv ut listan med for-loop
names = ["Max", "Victor", "Primus", "Adam"]

for n in names:
    print(n)

print("\n")


# 2. Ändra ett namn (t.ex. names[0] = "Anne Onym" ändrar första namnet)
names = ["Max", "Victor", "Primus", "Adam"]
names [0] = "Alfons"

for n in names:
    print(n)

print("\n")


# 3. Använd samma lista och ändra så programmet sparar ett nytt namn med append() och sedan skriver ut nya listan
names = ["Max", "Victor", "Primus", "Adam"]
names.append("Erik")

for n in names:
    print(n)


# 4. Låt programmet skriva ut antal namn som finns i listan med len()
names = ["Max", "Victor", "Primus", "Adam"]
print("Antal namn:", len(names))


# 5. Prova vad som händer när man tar bort ett namn med pop()
names = ["Max", "Victor", "Primus", "Adam"]
x = names.pop(3)
print(x)
print(names)


# 6. Använd samma lista och skapa en while-loop som låter folk skriva in hur många namn som helst
names = ["Max", "Victor", "Primus", "Adam"]

while True:

    addition = input("Skriv ett valfritt namn eller q för att avsluta programmet: ")

    if addition.lower() == "q":
        print("\n")
        print("Programmet avslutas")
        break

    names.append(addition)
    print("\n")

    for n in names:
        print(n)


# 7. Lägg till möjligheten att ta bort ett namn med funktionen pop()
names = ["Max", "Victor", "Primus", "Adam"]
number = int(input("Skriv ett nummer mellan 0-3: "))
names.pop(number)
print(names)


# 8. EXTRA: Titta på funktionen remove()
names = ["Max", "Victor", "Primus", "Adam"]
print(names)

name = input("Skriv ett namn som du vill ta bort: ")

if name in names:
    names.remove(name)
    print(names)
else:
    print("Namnet finns inte i listan.")