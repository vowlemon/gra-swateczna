from dziecko import *
from letter import List



while True:
    wybor = int(input("-"))

    if wybor == 1:
        kid = Dziecko()
        letter = List(kid)
        print(letter)
        print("Zachowanie dziecka: ")
        for i in letter.nadawca.zachowanie:
            print(i)

        #tutaj wybieranie czy grzeczne czy nie grzeczne ig



