from dziecko import Dziecko
from letter import List
from gracz import Gracz

gracz = Gracz()
while True:
    print("----MENU----")
    print("Oceń dziecko - 1")
    print("Grzeczne dzieci - 2")
    print("Niegrzeczne dzieci - 3")
    print("Wyjdź - 4")
    wybor = int(input("- "))

    if wybor == 1:
        kid = Dziecko()
        letter = List(kid)
        print(letter)
        print("Zachowanie dziecka: ")
        for i in letter.nadawca.zachowanie:
             print(i)
        gracz.ocen(letter)

    elif wybor == 2:
       gracz.pokaz_grzeczne()

    elif wybor == 3:
        gracz.pokaz_niegrzeczne()

    elif wybor == 4:
        break
