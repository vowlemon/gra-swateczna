import random

IMIONA = ["Adam", "Dawid", "Szymon", "Ania", "Tomek", "Tosia", "Julia", "Paweł", "Gabryś", "Paulina"]
DOBRE_ZACHOWANIA = ["Ustępowanie miejsca starszym w autobusie", "Mówienie 'dzień dobry', 'proszę' i 'dziękuję'", "Pomoc sąsiadowi w wniesieniu ciężkich zakupów", "Uważne słuchanie innych bez przerywania", "Segregowanie śmieci", "Przytrzymanie drzwi osobie idącej tuż za nami"]
ZLE_ZACHOWANIA = ["Przerywanie innym w trakcie rozmowy", "Głośne rozmowy telefoniczne w miejscu publicznym", "Śmiecenie na ulicy lub w lesie", "Używanie wulgaryzmów wobec innych", "Zaczepianie i popychanie innych"]
PREZENTY = ["Rower", "Książkę", "Telefon", "16GB RAM DDR6", "Laptop", "Klawiaturę", "Płytę CD", "Grę Komputerową"]

class Dziecko:

    def __init__(self):
        # self.imie = IMIONA[random.randint(0, len(IMIONA)-1)]
        self.imie = random.choice(IMIONA)

        self.prezent = random.choice(PREZENTY)

        self.zachowanie = []

        ilosc_dobrych = 0
        ilosc_zlych = 0
        while ilosc_dobrych+ilosc_zlych <= 3:
            ilosc_dobrych = random.randint(0, 4)
            ilosc_zlych = random.randint(0, 4)

        kopia_zachowan = DOBRE_ZACHOWANIA.copy()
        for i in range(ilosc_dobrych):
            wybrany_index = random.randint(0, len(kopia_zachowan)-1)
            wybrane = kopia_zachowan[wybrany_index]
            kopia_zachowan.pop(wybrany_index)
            self.zachowanie.append(wybrane)
        
        kopia_zachowan = ZLE_ZACHOWANIA.copy()
        for i in range(ilosc_zlych):
            wybrany_index = random.randint(0, len(kopia_zachowan)-1)
            wybrane = kopia_zachowan[wybrany_index]
            kopia_zachowan.pop(wybrany_index)
            self.zachowanie.append(wybrane)
        random.shuffle(self.zachowanie)

        if ilosc_dobrych > ilosc_zlych:
            self.grzeczny = True
        else:
            self.grzeczny = False

    def __repr__(self):
        return f"Dziecko({self.imie}, {self.prezent}, {self.zachowanie})"


dzieci = []
d1 = Dziecko()
dzieci.append(d1)

print(dzieci)

print(d1.zachowanie, d1.grzeczny)
