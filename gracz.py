class Gracz:
    def __init__(self):
        self.grzeczne = []
        self.niegrzeczne = []

    def ocen(self, dziecko):
        pass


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

