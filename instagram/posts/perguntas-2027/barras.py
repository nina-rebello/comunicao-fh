"""Barras com textura do slide 3 (Tempo): o dia de trabalho, com o atendimento fora da empresa (ida, atendimento e
volta) e dentro da empresa (só o atendimento). Esquema sem horas: as larguras não medem tempo real.
Tiffany: trabalho. Verde-profundo: o atendimento. A ida e a volta ficam hachuradas no HTML.
Uso: python3 instagram/posts/perguntas-2027/barras.py"""
import sys
from pathlib import Path
AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI.parent.parent / 'ferramentas'))
import textura
TIFFANY, PROFUNDO, ALTURA = (159, 197, 189), (47, 107, 100), 56
for nome, w, cor, seed in [('fora-a', 360, TIFFANY, 3), ('fora-b', 184, TIFFANY, 4), ('fora-at', 120, PROFUNDO, 5),
                           ('dentro-a', 488, TIFFANY, 6), ('dentro-b', 312, TIFFANY, 8), ('dentro-at', 120, PROFUNDO, 9)]:
    textura.marca(w, ALTURA, cor, seed=seed, sentido='v', alfa=.9).save(AQUI / 'fotos' / f'tx-dia-{nome}.png')
    print(nome, w)
