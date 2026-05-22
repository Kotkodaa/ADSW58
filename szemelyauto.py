from auto import Auto


class Szemelyauto(Auto):
    def __init__(self, rendszam, tipus, berleti_dij, ulohelyek_szama):
        super().__init__(rendszam, tipus, berleti_dij)
        self.ulohelyek_szama = ulohelyek_szama

    @property
    def ulohelyek_szama(self):
        return self.__ulohelyek_szama

    @ulohelyek_szama.setter
    def ulohelyek_szama(self, ertek):
        if ertek < 2:
            raise ValueError("A szemelyautonak legalabb 2 ulohellyel kell rendelkeznie.")
        self.__ulohelyek_szama = ertek

    def adatok(self):
        return f"Szemelyauto: {self}, ulohelyek szama: {self.ulohelyek_szama}"
