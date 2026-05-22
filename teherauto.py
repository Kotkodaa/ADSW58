from auto import Auto


class Teherauto(Auto):
    def __init__(self, rendszam, tipus, berleti_dij, teherbiras_kg):
        super().__init__(rendszam, tipus, berleti_dij)
        self.teherbiras_kg = teherbiras_kg

    @property
    def teherbiras_kg(self):
        return self.__teherbiras_kg

    @teherbiras_kg.setter
    def teherbiras_kg(self, ertek):
        if ertek <= 0:
            raise ValueError("A teherbiras csak pozitiv szam lehet.")
        self.__teherbiras_kg = ertek

    def adatok(self):
        return f"Teherauto: {self}, teherbiras: {self.teherbiras_kg} kg"
