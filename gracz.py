class Gracz:
    def __init__(self):
        self.grzeczne = []
        self.niegrzeczne = []

    def ocen(self, list_dziecka):
        while True:
            wybor = input("Grzeczne czy niegrzeczne? (g/n): ")
            if wybor == "g":
                self.grzeczne.append(list_dziecka.nadawca)
                break
            elif wybor == "n":
                self.niegrzeczne.append(list_dziecka.nadawca)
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

