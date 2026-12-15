# Ten skrypt oblicza prawd. oraz wart. oczekiwane dla wszystkich par (A, B)
# dla zmiennej p oraz tworzy tabelkę z tymi wartościami w latexu.
# Latex wymaga paczek booktabs, xfrac.

import pandas as pd
from sympy import symbols, latex

from metody import ComputePE, IntToCoins

colNames = ['A', 
            'B', 
            r'$\mathbb P(\tau_A < \tau_B)$', 
            r'$\mathbb E\tau$']
rows = [] # A, B, Prawd, E

p = symbols('p', real=True)

for i in range(8):
    A = IntToCoins(i)
    for j in range(i + 1, 8):
        B = IntToCoins(j)
        prawd, wartOczek = ComputePE(A, B, p)
        rows.append([A.upper(), 
                     B.upper(), 
                     f'${latex(prawd)}$', 
                     f'${latex(wartOczek)}$'])

df = pd.DataFrame(rows, columns=colNames)
latexCode = df.to_latex(index=False, 
                        escape=False, 
                        column_format='cccc') # to_latex oprócz pandas wymaga Jinja2

wiersze = latexCode.split('\n')
nowe_wiersze = []

for wiersz in wiersze:
    nowe_wiersze.append(wiersz)
    if wiersz.strip().endswith('\\\\'):
        nowe_wiersze.append('\\hline')

wynik = '\n'.join(nowe_wiersze).replace('\\hline\n\\bottomrule', '\\bottomrule')
wynik = wynik.replace('\\hline\n\\midrule', '\\midrule')

with open('allCoinTable.tex', 'w', encoding='utf-8') as f:
    f.write(wynik)
