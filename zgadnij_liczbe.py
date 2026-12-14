"""
Zgadnij liczbę – mała gra w Pythonie.

Komputer losuje liczbę od 1 do 100, a ty próbujesz ją zgadnąć.
Po każdej próbie dostajesz podpowiedź: za mało / za dużo.

Uruchomienie w terminalu:
    python3 zgadnij_liczbe.py
"""

import random

MIN = 1
MAX = 100


def ocen_strzal(strzal: int, sekret: int) -> str:
    """Porównuje strzał z wylosowaną liczbą i zwraca podpowiedź."""
    if strzal < sekret:
        return "Za mało!"
    if strzal > sekret:
        return "Za dużo!"
    return "Trafione!"


def wczytaj_liczbe() -> int:
    """Pyta gracza o liczbę, dopóki nie poda poprawnej."""
    while True:
        tekst = input(f"Podaj liczbę ({MIN}-{MAX}): ")
        if not tekst.strip().isdigit():
            print("To nie jest liczba, spróbuj jeszcze raz.")
            continue
        liczba = int(tekst)
        if not MIN <= liczba <= MAX:
            print(f"Liczba musi być z zakresu {MIN}-{MAX}.")
            continue
        return liczba


def graj() -> None:
    sekret = random.randint(MIN, MAX)
    proby = 0
    print("Wylosowałem liczbę. Zgadnij jaką!")

    while True:
        strzal = wczytaj_liczbe()
        proby += 1
        wynik = ocen_strzal(strzal, sekret)
        print(wynik)
        if wynik == "Trafione!":
            print(f"Brawo! Udało ci się w {proby} próbach.")
            break


if __name__ == "__main__":
    graj()
