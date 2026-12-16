"""Barras com textura (como as do carrossel de 11/11) para os slides 2 e 3. Escala única nos dois slides:
19,4 px por ponto percentual (36,5% = 708 px). Cinza: motivos que não são de saúde. Tiffany: a saúde.
Uso: python3 instagram/posts/pedido-de-demissao/barras.py"""
import sys
from pathlib import Path
AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI.parent.parent / 'ferramentas'))
import textura
CINZA, TIFFANY = (200, 201, 194), (159, 197, 189)
ESCALA, ALTURA = 708 / 36.5, 66
for nome, pct, cor, seed in [('365', 36.5, CINZA, 3), ('325', 32.5, CINZA, 4), ('247', 24.7, CINZA, 5),
                             ('230', 23.0, TIFFANY, 6), ('290', 29.0, TIFFANY, 8)]:
    w = round(pct * ESCALA)
    textura.marca(w, ALTURA, cor, seed=seed, sentido='v', alfa=.9).save(AQUI / 'fotos' / f'tx-barra-{nome}.png')
    print(nome, w)
