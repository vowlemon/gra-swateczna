class Gracz:
    def __init__(self):
        self.grzeczne = []
        self.niegrzeczne = []

    def ocen(self, dziecko):
        pass


    def pokaz_listy(self):
        print("Grzeczne:")
        for d in self.grzeczne:
            print(f"  - {d.imie} ({d.prezent})")

        print("Niegrzeczne:")
        for d in self.niegrzeczne:
            print(f"  - {d.imie} ({d.prezent})")

