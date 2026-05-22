from datetime import date

from auto import Auto
from berles import Berles


class Autokolcsonzo:
    def __init__(self, nev):
        self.nev = nev
        self.__autok = []
        self.__berlesek = []

    @property
    def nev(self):
        return self.__nev

    @nev.setter
    def nev(self, ertek):
        if not ertek or not ertek.strip():
            raise ValueError("A kolcsonzo neve nem lehet ures.")
        self.__nev = ertek.strip()

    @property
    def autok(self):
        return tuple(self.__autok)

    @property
    def berlesek(self):
        return tuple(self.__berlesek)

    def auto_hozzaadasa(self, auto):
        if not isinstance(auto, Auto):
            raise TypeError("Csak Auto tipusu objektum adhato hozza.")
        if self.auto_keresese(auto.rendszam) is not None:
            raise ValueError("Ilyen rendszamu auto mar szerepel a rendszerben.")
        self.__autok.append(auto)

    def auto_keresese(self, rendszam):
        rendszam = rendszam.strip().upper()
        for auto in self.__autok:
            if auto.rendszam == rendszam:
                return auto
        return None

    def datum_ervenyes(self, datum):
        return datum >= date.today()

    def auto_elerheto(self, rendszam, datum):
        rendszam = rendszam.strip().upper()
        return all(
            berles.auto.rendszam != rendszam or berles.datum != datum
            for berles in self.__berlesek
        )

    def auto_berlese(self, rendszam, datum, berlo_neve):
        auto = self.auto_keresese(rendszam)
        if auto is None:
            raise ValueError("Nem talalhato auto ezzel a rendszammal.")
        if not self.datum_ervenyes(datum):
            raise ValueError("Csak mai vagy jovobeli datumra lehet autot berelni.")
        if not self.auto_elerheto(rendszam, datum):
            raise ValueError("Ez az auto a megadott napon mar foglalt.")

        self.__berlesek.append(Berles(auto, datum, berlo_neve))
        return auto.berleti_dij

    def berles_lemondasa(self, rendszam, datum):
        rendszam = rendszam.strip().upper()
        for berles in self.__berlesek:
            if berles.auto.rendszam == rendszam and berles.datum == datum:
                self.__berlesek.remove(berles)
                return True
        raise ValueError("Nem talalhato ilyen berles.")
