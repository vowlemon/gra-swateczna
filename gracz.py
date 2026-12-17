import random
class Gracz:
    ocenione_dzieci = 0
    trafne_oceny = 0
    def __init__(self):
        self.grzeczne = []
        self.niegrzeczne = []

    def ocen(self, list_dziecka):
        while True:
            wybor = input("Grzeczne czy niegrzeczne? (g/n): ")
            if wybor == "g":
                self.grzeczne.append(list_dziecka.nadawca)
                if list_dziecka.nadawca.grzeczny == True:
                    self.trafne_oceny += 1
                print(f"To dziecko dostanie {list_dziecka.nadawca.prezent}")
                break
            elif wybor == "n":
                self.niegrzeczne.append(list_dziecka.nadawca)
                if list_dziecka.nadawca.grzeczny == False:
                    self.trafne_oceny += 1
                print(f"To dziecko dostanie {random.choice(["węgiel", "rózgę"])}")

                break
                
            print("Wpisz 'g' albo 'n'.")

    def _pokaz(self, tytul, dzieci):
        print(f"\n{tytul}:")
        if not dzieci:
            print("  (pusto)")
        for d in dzieci:
            print(f"  - {d.imie} ({d.prezent})")

    def pokaz_grzeczne(self):
        self._pokaz("Grzeczne", self.grzeczne)

    def pokaz_niegrzeczne(self):
        self._pokaz("Niegrzeczne", self.niegrzeczne)

