import random
from dziecko import *

class List:
    def __init__(self):
        self.nadawca = random.choice(dzieci)

    def __str__(self):
        return f"Drogi Mikołaju,\nNazywam się {self.nadawca.imie} i na święta chcę {self.nadawca.prezent}, mam nadzieję, że moje zachowanie cię nie niezadowoli :)"