
import numpy as np
import matplotlib.pyplot as plt
from statistics import mean
from fractions import Fraction

from generator import Generator
from common import Symbol
def wykresy(wzorzec_1, wzorzec_2, N: int =10000):
    p_values = np.linspace(0.1, 0.9, 1000)

    prawdopodobienstwa = []
    czasy_oczekiwane = []

    for p in p_values:
        alfabet = {"O": p, "R": 1 - p}

        with Generator(alfabet, (Symbol("dlugosc") == 3)) as gen:
            wzorzec1 = gen.Wzorzec(wzorzec_1)
            wzorzec2 = gen.Wzorzec(wzorzec_2)

            markov = gen.Markov(wzorzec1, wzorzec2)
            wyniki = markov.symuluj(N)

        prawdopodobienstwa.append(
            sum(w.wzorzec == wzorzec_1 for w in wyniki) / N
        )

        czasy_oczekiwane.append(
            mean(w.n for w in wyniki)
        )

    # P(tau_OOR < tau_ROR)
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(p_values, prawdopodobienstwa)
    ax.set_xlabel(r"$p = \mathbb{P}(O)$")
    ax.set_ylabel(rf"$\mathbb{{P}}(\tau_{{{wzorzec_1}}} < \tau_{{{wzorzec_2}}})$")
    ax.set_title(rf"$\mathbb{{P}}(\tau_{{{wzorzec_1}}} < \tau_{{{wzorzec_2}}})$ w zależności od $p$")
    ax.grid()
    fig.savefig(f"eksperymenty/prawdopodobienstwo_{wzorzec_1}_{wzorzec_2}.png", dpi=150, bbox_inches="tight")
    plt.show()

    # E[tau]
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(p_values, czasy_oczekiwane)
    ax.set_xlabel(r"$p = \mathbb{P}(O)$")
    ax.set_ylabel(r"$\mathbb{E}[\tau]$")
    ax.set_title(rf"$\mathbb{{E}}[\tau]$ w zależności od $p$ wzorców {wzorzec_1} i {wzorzec_2}")
    ax.grid()
    fig.savefig(f"eksperymenty/czas_oczekiwany_{wzorzec_1}_{wzorzec_2}.png", dpi=150, bbox_inches="tight")
    plt.show()

wykresy("OOR", "ROR", N = 10000)
wykresy("OOO", "RRR", N = 10000)
wykresy("OOO", "OOR", N = 10000)
wykresy("ORO", "RRR", N = 10000)



