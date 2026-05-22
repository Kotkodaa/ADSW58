from datetime import date

from auto import Auto


class Berles:
    def __init__(self, auto, datum, berlo_neve):
        self.auto = auto
        self.datum = datum
        self.berlo_neve = berlo_neve

    @property
    def auto(self):
        return self.__auto

    @auto.setter
    def auto(self, ertek):
        if not isinstance(ertek, Auto):
            raise TypeError("A berleshez ervenyes auto szukseges.")
        self.__auto = ertek

    @property
    def datum(self):
        return self.__datum

    @datum.setter
    def datum(self, ertek):
        if not isinstance(ertek, date):
            raise TypeError("A datum tipusa ervenytelen.")
        self.__datum = ertek

    @property
    def berlo_neve(self):
        return self.__berlo_neve

    @berlo_neve.setter
    def berlo_neve(self, ertek):
        if not ertek or not ertek.strip():
            raise ValueError("A berlo neve nem lehet ures.")
        self.__berlo_neve = ertek.strip()

    def __str__(self):
        return (
            f"{self.datum} | {self.auto.rendszam} - {self.auto.tipus} | "
            f"Berlo: {self.berlo_neve} | Ar: {self.auto.berleti_dij} Ft"
        )
