from abc import ABC, abstractmethod


class Auto(ABC):
    def __init__(self, rendszam, tipus, berleti_dij):
        self.rendszam = rendszam
        self.tipus = tipus
        self.berleti_dij = berleti_dij

    @property
    def rendszam(self):
        return self.__rendszam

    @rendszam.setter
    def rendszam(self, ertek):
        if not ertek or not ertek.strip():
            raise ValueError("A rendszam nem lehet ures.")
        self.__rendszam = ertek.strip().upper()

    @property
    def tipus(self):
        return self.__tipus

    @tipus.setter
    def tipus(self, ertek):
        if not ertek or not ertek.strip():
            raise ValueError("A tipus nem lehet ures.")
        self.__tipus = ertek.strip()

    @property
    def berleti_dij(self):
        return self.__berleti_dij

    @berleti_dij.setter
    def berleti_dij(self, ertek):
        if ertek <= 0:
            raise ValueError("A berleti dij csak pozitiv szam lehet.")
        self.__berleti_dij = ertek

    @abstractmethod
    def adatok(self):
        pass

    def __str__(self):
        return f"{self.rendszam} - {self.tipus} ({self.berleti_dij} Ft/nap)"
