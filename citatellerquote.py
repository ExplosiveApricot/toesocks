"""
Projekt 1: Personlig citatbank
Ett menybaserat program för att hantera citat med filhantering.
"""
import json
import random

def ladda_citat_fran_fil(filnamn):
    """
    Laddar citat från en JSON-fil.
    
    Parametrar:
        filnamn (str): Namnet på filen att läsa från
    
    Returnerar:
        list: En lista med alla citat.
              Returnerar tom lista om filen inte finns.
    """
    try:
        with open(filnamn, "r", encoding="utf8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

    

def spara_citat_till_fil(citatlista, filnamn):
    """
    Sparar alla citat till en JSON-fil.
    
    Parametrar:
        citatlista (list): Listan med citat som ska sparas
        filnamn (str): Namnet på filen att skriva till
    """
    with open(filnamn, "w", encoding="utf8") as f:
        json.dump(citatlista, f, ensure_ascii=False, indent=2)


def visa_alla_citat(citatlista):
    """
    Skriver ut alla citat med numrering.
    
    Parametrar:
        citatlista (list): Listan med citat som ska visas
    """
    if not citatlista:
        print("Inga citat att visa.")
        return

    for index, item in enumerate(citatlista, start=1):
        if isinstance(item, dict):
            print(f"{index}. \"{item.get('citat')}\" - {item.get('person')}")
        else:
            print(f"{index}. {item}")


def lagg_till_citat(citatlista):
    """
    Lägger till ett nytt citat i listan.
    Användaren får mata in citat och författare.
    
    Parametrar:
        citatlista (list): Listan som citatet ska läggas till i
    
    Returnerar:
        bool: True om citatet lades till, False annars
    """
    citat = input("Vad är citatet du vill lägga till? ").strip()
    forfattare = input("Vem uttryckte detta citat? ").strip()

    if not citat or not forfattare:
        print("Du måste ange både ett citat och en författare.")
        return False

    citatlista.append({"person": forfattare, "citat": citat})
    return True


def slumpa_citat(citatlista):
    """
    Visar ett slumpmässigt citat från listan.
    
    Parametrar:
        citatlista (list): Listan att välja citat från
    """
    if not citatlista:
        print("Det finns inga citat att slumpa.")
        return

    item = random.choice(citatlista)
    if isinstance(item, dict):
        print(f"\"{item.get('citat')}\" - {item.get('person')}")
    else:
        print(item)


def huvudprogram():
    """
    Huvudprogrammet som styr menyn och programflödet.
    """
    citat_lista = ladda_citat_fran_fil("feet.json")
    meny_öppen = True
    while meny_öppen:
        val = input("""
Vad vill du göra?
1. Skriva ett nytt citat
2. Visa alla citat
3. Visa ett slumpat citat
4. Avsluta
-->""")
        if val == "1":
            if lagg_till_citat(citat_lista):
                spara_citat_till_fil(citat_lista, "feet.json")
                print("Citatet har sparats!")
        elif val == "2":
            visa_alla_citat(citat_lista)
        elif val == "3":
            slumpa_citat(citat_lista)
        elif val == "4":
            meny_öppen = False
            print("Hej då!")
        else:
            print("Inte ett giltigt val. Försök igen.")
    # 3. Hantera användarens val med if/elif/else

        
    # 4. Vid val 2: lägg till citat och spara med spara_citat_till_fil()
    # 5. Vid val 4: avsluta loopen


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()