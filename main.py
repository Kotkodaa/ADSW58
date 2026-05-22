from datetime import date, datetime

from autokolcsonzo import Autokolcsonzo
from szemelyauto import Szemelyauto
from teherauto import Teherauto


def datum_bekerese():
    datum_szoveg = input("Datum (EEEE-HH-NN): ").strip()
    try:
        return datetime.strptime(datum_szoveg, "%Y-%m-%d").date()
    except ValueError as hiba:
        raise ValueError("Hibas datumformatum. Pelda: 2026-06-15") from hiba


def kezdo_adatok_betoltese():
    kolcsonzo = Autokolcsonzo("Vizsga Autokolcsonzo")

    kolcsonzo.auto_hozzaadasa(Szemelyauto("ABC-123", "Toyota Corolla", 12000, 5))
    kolcsonzo.auto_hozzaadasa(Szemelyauto("DEF-456", "Suzuki Swift", 9000, 5))
    kolcsonzo.auto_hozzaadasa(Teherauto("GHI-789", "Ford Transit", 18000, 1400))

    kolcsonzo.auto_berlese("ABC-123", date(2026, 6, 1), "Kiss Anna")
    kolcsonzo.auto_berlese("DEF-456", date(2026, 6, 2), "Nagy Bela")
    kolcsonzo.auto_berlese("GHI-789", date(2026, 6, 3), "Toth Csaba")
    kolcsonzo.auto_berlese("ABC-123", date(2026, 6, 4), "Szabo Dora")

    return kolcsonzo


def autok_listazasa(kolcsonzo):
    if not kolcsonzo.autok:
        print("Nincs auto a rendszerben.")
        return

    for auto in kolcsonzo.autok:
        print(auto.adatok())


def berlesek_listazasa(kolcsonzo):
    if not kolcsonzo.berlesek:
        print("Nincs aktualis berles.")
        return

    rendezett_berlesek = sorted(kolcsonzo.berlesek, key=lambda berles: berles.datum)
    for index, berles in enumerate(rendezett_berlesek, start=1):
        print(f"{index}. {berles}")


def menu_megjelenitese(kolcsonzo):
    print(f"\n{kolcsonzo.nev}")
    print("1. Autok listazasa")
    print("2. Auto berlese")
    print("3. Berles lemondasa")
    print("4. Berlesek listazasa")
    print("0. Kilepes")


def auto_berlese_menu(kolcsonzo):
    print("\nElerheto autok:")
    autok_listazasa(kolcsonzo)
    rendszam = input("Berelni kivant auto rendszama: ")
    datum = datum_bekerese()
    berlo_neve = input("Berlo neve: ")
    ar = kolcsonzo.auto_berlese(rendszam, datum, berlo_neve)
    print(f"Sikeres berles. Fizetendo: {ar} Ft")


def berles_lemondasa_menu(kolcsonzo):
    print("\nAktualis berlesek:")
    berlesek_listazasa(kolcsonzo)
    rendszam = input("Lemondando berles autojanak rendszama: ")
    datum = datum_bekerese()
    kolcsonzo.berles_lemondasa(rendszam, datum)
    print("A berles sikeresen lemondva.")


def main():
    kolcsonzo = kezdo_adatok_betoltese()

    while True:
        menu_megjelenitese(kolcsonzo)
        valasztas = input("Valasztas: ").strip()

        try:
            if valasztas == "1":
                autok_listazasa(kolcsonzo)
            elif valasztas == "2":
                auto_berlese_menu(kolcsonzo)
            elif valasztas == "3":
                berles_lemondasa_menu(kolcsonzo)
            elif valasztas == "4":
                berlesek_listazasa(kolcsonzo)
            elif valasztas == "0":
                print("Viszontlatasra!")
                break
            else:
                print("Ervenytelen menuvalasztas.")
        except (ValueError, TypeError) as hiba:
            print(f"Hiba: {hiba}")


if __name__ == "__main__":
    main()
