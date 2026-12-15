# zewnetrzne
from itertools import product
from fractions import Fraction
from pathlib import Path
from itertools import product, combinations

import matplotlib.pyplot as plt
from statistics import mean

# nasze
from generator import Generator
from common import Symbol


def narysuj_i_pokaz(generator):
    generator.graf.draw("graf_zdeterminowany").render()
    generator.graf_niezdeterminowany.draw("graf_niezdeterminowany").render()
    generator.macierz.draw("macierz_markowa").render()

    return

def wzorce_dlugosci(n: int):
    """Generuje funkcję symulującą pary napisów długości n dla wielu p."""

    def inner(p_values, symuluj_n_krokow: int = 10000):
        napisy = [
            "".join(symbols)
            for symbols in product(("O", "R"), repeat=n)
        ]

        pary_wzorcow = list(
            combinations(napisy, 2)
        )

        wyniki = {}

        for napis1, napis2 in pary_wzorcow:
            para = (napis1, napis2)
            wyniki[para] = {}

            for p in p_values:
                alfabet = {"O": p, "R": 1 - p}

                with Generator(alfabet, (Symbol("dlugosc") == n)) as gen:
                    wzorzec1 = gen.Wzorzec(napis1)
                    wzorzec2 = gen.Wzorzec(napis2)
                    parowy_markov = gen.Markov(wzorzec1, wzorzec2)
                    wyniki_dla_pary = parowy_markov.symuluj(symuluj_n_krokow)

                wyniki[para][p] = wyniki_dla_pary

        print(wyniki)
        return wyniki

    return inner




def main():

    # niech alfabet będzie bezprefiksowy i niech alfabet będzie miał tylko znaki, które są pojedynczymi tokenami
    # przykład, kiedy alfabet nie jest bezprefiksowy, ale da się zrobić dekoding: {0, 01, 11}
    # https://en.wikipedia.org/wiki/Sardinas%E2%80%93Patterson_algorithm

    # Można rozszerzyć te wzorce, żeby nie były tylko literałami, ale też wyrażeniami regularnymi z lookbackiem.
    # To modelowałoby proces Markowa który "pamiętałby" od n-tego kroku k-kroków do tyłu.
    # Przykład:
    # wzorzec1 = gen.Wzorzec("B.{4}AAB")
    # wzorzec byłby listą napisów, które mają na początku B, 4 dowolne litery (z alfabetu) i na końcu AAB.
    # Wtedy każdy napis z tej listy byłby stanem końcowym.
    # W algorytmie konstrukcji przestrzeni stanów takie wyrażenie regularne byłoby prekomputowane do listy wszystkich możliwych
    # napisów spełniających warunek B na początku, 4 dowolne litery i AAB na końcu.
    # Można jeszcze skomplikować pisząc wzorzec, który ma na początku B, 2 miejsca do przodu nie ma A, 2 miejsca znowu do przodu mamy AAB
    # wzorzec 1 = gen.Wzorzec("B.{2}[^A].{2}AAB")
    # Albo pisać wzorce, które mają cały alfabet A-Z i jednocześnie te same warunki co wcześniej.
    # wzorzec1 = gen.Wzorzec("B.{2}[^ABC].{2}AAB")
    # wzorzec, który nie ma ani A, ani B, ani C na 6 miejscu od końca, ale ma dozwolone przynajmniej literki A, B, C
    # kropka to tzw. wildcard, który przepuści match bez względu na to, jaki znaczek tam występuje.
    # Zaimplementowany proces Markowa, który patrzy się k miejsc do tyłu, potrzebuje funkcji (najlepiej anonimowej),
    # która jest wywoływana w trakcie budowy macierzy Markowa.
    # Taka funkcja będzie budować prawdopodobieństwa warunkowe, które będą prawdopodobieństwami przejścia ze stanu i do stanu j.

    wzorce_dlugosci_trzy = wzorce_dlugosci(3)
    pary = wzorce_dlugosci_trzy([Fraction(1, 2)])

    """for (lewy, prawy), wyniki_dla_p in pary.items():

        folder_tabel = Path("tabele")
        folder_tabel.mkdir(exist_ok=True)

        fig, ax = plt.subplots()
        tabela = ax.table(
            cellText=[
                [f"{prob}" for prob in [sum(w.wzorzec == lewy for w in wyniki_dla_p[p]) / len(wyniki_dla_p[p]) for p in wyniki_dla_p]],
                [f"{mean(wynik.n for wynik in wyniki_dla_p[p])}" for p in wyniki_dla_p],
            ],
            rowLabels=["Prawdopodobieństwo że lewy wygra", "Próbkowy oczekiwany czas gry"],
            colLabels=[f"P(A) = {p}" for p in wyniki_dla_p],
            cellLoc="center",
            loc="center",
        )


        ax.set_title(f"lewy: {lewy} | prawy: {prawy}")
        ax.axis("off")
        tabela.auto_set_font_size(False)
        tabela.set_fontsize(9)
        tabela.scale(1.2, 1.5)

        fig.savefig(
            folder_tabel / f"tabela_{lewy}_{prawy}.png",
            bbox_inches="tight",
            dpi=150,
        )
        plt.close(fig)"""

        
    folder_tabel = Path("tabele")
    folder_tabel.mkdir(exist_ok=True)

    wiersze = []

    for (lewy, prawy), wyniki_dla_p in pary.items():
        wyniki = wyniki_dla_p[Fraction(1, 2)]

        prawdopodobienstwo = (
            sum(w.wzorzec == lewy for w in wyniki) / len(wyniki)
        )
        sredni_czas = mean(wynik.n for wynik in wyniki)

        wiersze.append([
            lewy,
            prawy,
            f"{prawdopodobienstwo:.4f}",
            f"{sredni_czas:.2f}"
        ])

    fig, ax = plt.subplots(figsize=(8, max(4, len(wiersze) * 0.3)))

    tabela = ax.table(
        cellText=wiersze,
        colLabels=[
            "Lewy wzorzec",
            "Prawy wzorzec",
            r"$\mathbb{P}(\tau_A < \tau_B)$",
            "Średni czas gry"
        ],
        cellLoc="center",
        loc="center"
    )

    fig.suptitle("Wyniki symulacji dla P(O) = 1/2", y=0.98)
    ax.axis("off")

    tabela.auto_set_font_size(False)
    tabela.set_fontsize(9)
    tabela.scale(1.2, 1.5)

    fig.savefig(
        folder_tabel / "wyniki_wszystkie_pary.png",
        bbox_inches="tight",
        dpi=150
    )

    plt.close(fig)


    return

main()