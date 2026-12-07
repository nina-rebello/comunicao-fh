"""Gera as imagens do carrossel de 07/12 (sono) que o Canva precisa receber prontas, no padrão do carrossel de 18/11
(nr01-afastamentos): fundos com granulado, marca-textos com textura e degradês em PNG.

- fundos: copiados do carrossel de 18/11 (creme com brilho Tiffany, papel, Tiffany e o creme do fim);
- foto do slide 6: a sala do Escritório do Cuidado recortada em 1080 x 440 (2x);
- degradês em PNG (o Canva ignora o linear-gradient): a sombra da capa e a do alto da foto do slide 6;
- marca-textos: mede cada linha [data-mk] do slides.html (instagram/ferramentas/medir-marcas.mjs), gera a textura no
  tamanho certo e acerta a imagem <img data-tx="...">. Ids que começam com "b-" saem em branco (sobre o Tiffany).

Uso: python3 instagram/posts/sono-nota/gerar.py
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / 'instagram' / 'ferramentas'))
import textura  # noqa: E402

FOTOS = AQUI / 'fotos'
TIFFANY = (159, 197, 189)
BRANCO = (255, 255, 255)


def fundos():
    origem = RAIZ / 'instagram/posts/nr01-afastamentos/fotos'
    for f in ('fundo-capa.jpg', 'fundo-papel.jpg', 'fundo-tiffany.jpg', 'fundo-fim.jpg'):
        shutil.copy(origem / f, FOTOS / f)


def recorte_foto(src, nome, w, h, fx, fy):
    im = Image.open(src).convert('RGB')
    escala = max(2 * w / im.width, 2 * h / im.height)
    im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
    x = min(max(round(im.width * fx - w), 0), im.width - 2 * w)
    y = min(max(round(im.height * fy - h), 0), im.height - 2 * h)
    im.crop((x, y, x + 2 * w, y + 2 * h)).save(FOTOS / nome, quality=90)


def degrade(w, h, paradas, cor, nome):
    """paradas: [(posição 0 a 1, opacidade)], interpolação linear vertical, como o linear-gradient do CSS."""
    col = Image.new('L', (1, h))
    for y in range(h):
        t = y / (h - 1)
        a = paradas[-1][1]
        for (t0, a0), (t1, a1) in zip(paradas, paradas[1:]):
            if t0 <= t <= t1:
                a = a0 + (a1 - a0) * (t - t0) / (t1 - t0)
                break
        col.putpixel((0, y), round(a * 255))
    im = Image.new('RGBA', (w, h), (*cor, 0))
    im.putalpha(col.resize((w, h)))
    im.save(FOTOS / nome, optimize=True)


def marcas(nome, seed=11):
    html_p = AQUI / nome
    html = html_p.read_text(encoding='utf-8')
    saida = subprocess.run(['node', str(RAIZ / 'instagram/ferramentas/medir-marcas.mjs'), str(html_p)],
                           check=True, capture_output=True, text=True).stdout
    for i, m in enumerate(json.loads(saida)):
        x, y, w, h = m['x'] - 4, m['y'] + 3, m['w'] + 8, m['h'] - 4
        cor, alfa = (BRANCO, .78) if m['id'].startswith('b-') else (TIFFANY, .86)
        textura.marca(w, h, cor, seed=seed + i, alfa=alfa).save(FOTOS / f"tx-mk-{m['id']}.png")
        estilo = f'left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px'
        html = re.sub(rf'(<img [^>]*data-tx="{m["id"]}"[^>]*style=")[^"]*(")', rf'\g<1>{estilo}\g<2>', html)
        print('marca-texto', m['id'], estilo)
    html_p.write_text(html, encoding='utf-8')


if __name__ == '__main__':
    fundos()
    recorte_foto(RAIZ / 'instagram/marca/espaco/sala-atendimento-e-espera.jpg', 'sn-06-foto.jpg', 1080, 440, .5, .55)
    degrade(216, 270, [(0, 0), (.58, 0), (.78, .55), (1, .78)], (10, 18, 20), 'sombra-capa.png')
    degrade(216, 34, [(0, .45), (1, 0)], (12, 17, 16), 'sombra-topo.png')
    marcas('slides.html')
    print('ok')
