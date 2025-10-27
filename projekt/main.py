# Jednoduchá kalkulačka v Pythone

def scitaj(x, y):
    return x + y

def odcitaj(x, y):
    return x - y

def nasob(x, y):
    return x * y

def del(x, y):
    if y == 0:
        return "Chyba! Delenie nulou nie je možné."
    return x / y

def kalkulacka():
    print("Vyber operáciu:")
    print("1. Sčítanie")
    print("2. Odčítanie")
    print("3. Násobenie")
    print("4. Delenie")

    volba = input("Zadaj voľbu (1/2/3/4): ")

    if volba in ('1', '2', '3', '4'):
        try:
            cislo1 = float(input("Zadaj prvé číslo: "))
            cislo2 = float(input("Zadaj druhé číslo: "))
        except ValueError:
            print("Neplatný vstup! Zadaj len čísla.")
            return

        if volba == '1':
            print(f"Výsledok: {scitaj(cislo1, cislo2)}")

        elif volba == '2':
            print(f"Výsledok: {odcitaj(cislo1, cislo2)}")

        elif volba == '3':
            print(f"Výsledok: {nasob(cislo1, cislo2)}")

        elif volba == '4':
            print(f"Výsledok: {del(cislo1, cislo2)}")

    else:
        print("Neplatná voľba!")

# Spustenie kalkulačky
kalkulacka()
