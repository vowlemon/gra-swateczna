from dziecko import Dziecko
from letter import List
from gracz import Gracz

gracz = Gracz()
while True:
    print("----MENU----")
    print("Instrukcja oceniania - 1")
    print("Oceń dziecko - 2")
    print("Grzeczne dzieci - 3")
    print("Niegrzeczne dzieci - 4")
    print("Pokaż punkty - 5")
    print("Zakończ - 6")

    wybor = input("- ")

    if wybor == "1":
        print("Instrukcja oceniania: ")
        print("Dziecko jest grzeczne, jeżeli dobre zachowania > złe zachowania")
        print("W innym przypadku, jest niegrzeczne")

    if wybor == "2":
        gracz.ocenione_dzieci += 1
        kid = Dziecko()
        letter = List(kid)
        print(letter)
        print("Zachowanie dziecka: ")
        for i in letter.nadawca.zachowanie:
             print(i)
        gracz.ocen(letter)

    elif wybor == "3":
       gracz.pokaz_grzeczne()

    elif wybor == "4":
        gracz.pokaz_niegrzeczne()

    elif wybor == "5":
        print(f"Ocenione dzieci: {gracz.ocenione_dzieci}\nTrafne oceny: {gracz.trafne_oceny}")

    elif wybor == "6":
        break

    else:
        print("wybierz jedną z opcji")

print(f"Punkty: {gracz.trafne_oceny}/{gracz.ocenione_dzieci}")