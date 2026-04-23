import random
import json

# === FILHANTERING ===

def ladda_highscore(filnamn="highscore.json"):
    try:
        with open(filnamn, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def spara_highscore(highscore_lista, filnamn="highscore.json"):
    with open(filnamn, "w", encoding="utf-8") as f:
        json.dump(highscore_lista, f, indent=4, ensure_ascii=False)


# === SPELMECKANIK ===

def spela_omgang():
    tal = random.randint(1, 100)
    gissningar = 0

    while True:
        try:
            gissning = int(input("Gissa ett tal mellan 1 och 100: "))
            gissningar += 1

            if gissning < tal:
                print("För lågt!")
            elif gissning > tal:
                print("För högt!")
            else:
                print(f"Rätt! Du klarade det på {gissningar} gissningar.")
                return gissningar

        except ValueError:
            print("Skriv ett giltigt heltal!")


# === HIGHSCORE-VISNING ===

def visa_highscore(highscore_lista):
    if not highscore_lista:
        print("Ingen highscore ännu.")
        return

    sorterad = sorted(highscore_lista, key=lambda x: x["gissningar"])

    print("\n=== HIGHSCORE ===")
    for i, spelare in enumerate(sorterad, start=1):
        print(f"{i}. {spelare['namn']} - {spelare['gissningar']} gissningar")
    print()


# === HUVUDPROGRAM ===

def huvudprogram():
    highscore_lista = ladda_highscore()

    while True:
        print("\n=== MENY ===")
        print("1. Spela ny omgång")
        print("2. Visa highscore")
        print("3. Avsluta")

        val = input("Välj ett alternativ: ")

        if val == "1":
            antal = spela_omgang()
            namn = input("Skriv ditt namn: ")

            ny_post = {"namn": namn, "gissningar": antal}
            highscore_lista.append(ny_post)

            spara_highscore(highscore_lista)

        elif val == "2":
            visa_highscore(highscore_lista)

        elif val == "3":
            print("Hej då!")
            break

        else:
            print("Ogiltigt val, försök igen.")


# Starta programmet
if __name__ == "__main__":
    huvudprogram()