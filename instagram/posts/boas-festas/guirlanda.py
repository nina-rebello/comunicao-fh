"""Desenha a guirlanda do post de Natal (D11, 24/12) em SVG: folhas em três tons da marca (verde-tinta, verde-profundo
e Tiffany) ao redor de um anel, frutinhas douradas e o laço embaixo. Sorteio com semente fixa, então o desenho se repete.
Uso: python3 instagram/posts/boas-festas/guirlanda.py  (grava guirlanda.svg nesta pasta)"""
import math, random
from pathlib import Path
AQUI = Path(__file__).parent
W, H = 600, 640           # área do SVG; o centro do anel fica no meio
CX, CY, R = 300, 290, 195
OURO, TINTA, PROFUNDO, TIFFANY, CREME = '#C49A45', '#1F3A36', '#2F6B64', '#9FC5BD', '#EDECE5'
rnd = random.Random(24)

def folha(x, y, ang, comp, larg, cor, nervura=True):
    """Folha em amêndoa com a base em (x, y), apontando para o ângulo ang (graus)."""
    d = f'M0,0 C{comp*.28:.1f},{-larg:.1f} {comp*.78:.1f},{-larg*.8:.1f} {comp:.1f},0 C{comp*.78:.1f},{larg*.8:.1f} {comp*.28:.1f},{larg:.1f} 0,0Z'
    s = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"><path d="{d}" fill="{cor}"/>'
    if nervura:
        s += f'<path d="M{comp*.08:.1f},0 L{comp*.86:.1f},0" stroke="{CREME}" stroke-opacity=".28" stroke-width="1.6" stroke-linecap="round"/>'
    return s + '</g>'

partes = []
# três camadas: as de trás, mais escuras e maiores; as da frente, mais claras e menores
for cor, n, comp, larg, faixa in [(TINTA, 130, (60, 78), (15, 20), 40), (PROFUNDO, 140, (50, 66), (12, 17), 44),
                                  (TIFFANY, 80, (36, 50), (9, 12), 40)]:
    for i in range(n):
        t = (i + rnd.random() * .8) / n * 2 * math.pi
        if abs(math.degrees(t) - 90) < 12 and cor == TIFFANY:
            continue                                  # o laço cobre o pé do anel
        r = R + rnd.uniform(-faixa, faixa)
        x, y = CX + r * math.cos(t), CY + r * math.sin(t)
        # todas giram no mesmo sentido do anel, com um pouco de abertura para dentro ou para fora
        ang = math.degrees(t) + 90 + rnd.uniform(-38, 38) + (r - R) * .6
        partes.append(folha(x, y, ang, rnd.uniform(*comp), rnd.uniform(*larg), cor, nervura=cor != TIFFANY))
# frutinhas douradas em cachos de três
for i in range(12):
    t = (i + .5) / 12 * 2 * math.pi + .15
    if abs(math.degrees(t) % 360 - 90) < 25:
        continue
    r = R + rnd.uniform(-14, 14)
    x, y = CX + r * math.cos(t), CY + r * math.sin(t)
    for dx, dy, rr in [(0, 0, 7), (11, 5, 5.5), (3, 12, 5)]:
        partes.append(f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="{rr}" fill="{OURO}"/>')

# laço dourado no pé do anel
bx, by = CX, CY + R
laco = f'''<g transform="translate({bx},{by})">
  <path d="M-6,4 C-24,40 -40,78 -52,112 L-30,104 L-22,126 C-14,88 -6,48 4,10Z" fill="{OURO}"/>
  <path d="M6,4 C24,40 40,78 52,112 L30,104 L22,126 C14,88 6,48 -4,10Z" fill="{OURO}"/>
  <path d="M-8,-2 C-40,-46 -96,-46 -96,-8 C-96,26 -44,22 -8,6Z" fill="{OURO}"/>
  <path d="M8,-2 C40,-46 96,-46 96,-8 C96,26 44,22 8,6Z" fill="{OURO}"/>
  <path d="M-20,-4 C-46,-28 -78,-26 -80,-8" fill="none" stroke="#A88236" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>
  <path d="M20,-4 C46,-28 78,-26 80,-8" fill="none" stroke="#A88236" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>
  <rect x="-16" y="-16" width="32" height="30" rx="10" fill="#B48A3B"/>
</g>'''
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n' + '\n'.join(partes) + '\n' + laco + '\n</svg>\n'
(AQUI / 'guirlanda.svg').write_text(svg)
print('ok', len(partes), 'peças')
