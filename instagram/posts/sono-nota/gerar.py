"""Gera as imagens do carrossel de 07/12 (sono) que o Canva precisa receber prontas, no padrão do carrossel de 18/11
(nr01-afastamentos): fundos com granulado, marca-textos com textura e degradês em PNG.

- fundos: copiados do carrossel de 18/11 (creme com brilho Tiffany, papel, Tiffany e o creme do fim);
- foto do slide 6: a sala do Escritório do Cuidado recortada em 1080 x 440 (2x);
- degradês em PNG (o Canva ignora o linear-gradient): a sombra da capa e a do alto da foto do slide 6;
- marca-textos: mede cada linha [data-mk] do slides.html (instagram/ferramentas/medir-marcas.mjs), gera a textura no
  tamanho certo e acerta a imagem <img data-tx="...">. Ids que começam com "b-" saem em branco (sobre o Tiffany).

Uso: python3 instagram/posts/sono-nota/gerar.py          (imagens e marca-textos)
     python3 instagram/posts/sono-nota/gerar.py canva    (canva-src.html e canva.html, abaixo de 10 MB)
O Canva só importa arquivos de até 10 MB: na versão do Canva, os fundos, os marca-textos e a smartband vão em cópias
leves (fotos-canva/, em 1x), trocadas no canva-src.html depois do achatar.mjs.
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


def sombra_cartao(w, h):
    """Sombra do cartão em PNG, como o box-shadow 0 24px 44px -28px rgba(20,27,27,.4) (o Canva ignora box-shadow).
    A imagem tem 80 px de folga em volta do cartão."""
    from PIL import ImageDraw, ImageFilter
    f = 2
    im = Image.new('L', ((w + 160) * f, (h + 160) * f), 0)
    ImageDraw.Draw(im).rounded_rectangle([(80 + 28) * f, (80 + 28 + 24) * f, (80 + w - 28) * f, (80 + h - 28 + 24) * f],
                                         radius=26 * f, fill=round(.4 * 255))
    im = im.filter(ImageFilter.GaussianBlur(22 * f))
    out = Image.new('RGBA', im.size, (20, 27, 27, 0))
    out.putalpha(im)
    out.save(FOTOS / f'sombra-card-{w}x{h}.png', optimize=True)


def seta():
    """A seta à mão do slide 4 (curva e ponta), em PNG 2x, no verde-escuro do texto."""
    from PIL import ImageDraw
    f = 8
    im = Image.new('RGBA', (90 * f, 130 * f), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    p0, p1, p2, p3 = (34, 4), (14, 44), (22, 84), (56, 116)
    pts = []
    for i in range(61):
        t = i / 60
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x * f, y * f))
    cor, lw = (31, 58, 54, 255), round(2.6 * f)
    d.line(pts, fill=cor, width=lw, joint='curve')
    d.line([(34 * f, 116 * f), (58 * f, 118 * f), (56 * f, 94 * f)], fill=cor, width=lw, joint='curve')
    for x, y in (pts[0], pts[-1], (34 * f, 116 * f), (56 * f, 94 * f), (58 * f, 118 * f)):
        d.ellipse([x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2], fill=cor)
    im.resize((180, 260), Image.LANCZOS).save(FOTOS / 'seta.png', optimize=True)


def vaga_capa():
    """Quadro liso no lugar da imagem da capa (a imagem é da Nina e entra no Canva por upload privado)."""
    (AQUI / 'fotos-canva').mkdir(exist_ok=True)
    Image.new('RGB', (270, 338), (43, 58, 70)).save(AQUI / 'fotos-canva' / 'vaga-sn-01.png', optimize=True)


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


def canva():
    leve = AQUI / 'fotos-canva'
    leve.mkdir(exist_ok=True)
    trocas = {}
    for f in sorted(FOTOS.iterdir()):
        if f.name.startswith('fundo-') or f.name == 'sn-06-foto.jpg':
            Image.open(f).convert('RGB').resize((1080, 1350) if f.name.startswith('fundo-') else (1080, 440),
                                                Image.LANCZOS).save(leve / f.name, quality=84)
        elif f.name.startswith('tx-mk-') or f.name == 'smartband-sono.png':
            im = Image.open(f)
            fator = 1.5 if f.name == 'smartband-sono.png' else 2
            im.resize((round(im.width / fator), round(im.height / fator)), Image.LANCZOS).save(leve / f.name, optimize=True)
        else:
            continue
        trocas[f'src="fotos/{f.name}"'] = f'src="fotos-canva/{f.name}"'
    src = AQUI / 'canva-src.html'
    subprocess.run(['node', str(RAIZ / 'instagram/ferramentas/achatar.mjs'), str(AQUI / 'slides.html'), str(src),
                    str(AQUI / 'canva-vagas.json')], check=True)
    html = src.read_text(encoding='utf-8')
    for a, b in trocas.items():
        html = html.replace(a, b)
    src.write_text(html, encoding='utf-8')
    subprocess.run(['node', str(RAIZ / 'instagram/ferramentas/canva.mjs'), str(src), str(AQUI / 'canva.html')], check=True)
    print('canva.html', round((AQUI / 'canva.html').stat().st_size / 1e6, 1), 'MB')


if __name__ == '__main__' and sys.argv[1:] == ['canva']:
    canva()
elif __name__ == '__main__':
    fundos()
    recorte_foto(RAIZ / 'instagram/marca/espaco/sala-atendimento-e-espera.jpg', 'sn-06-foto.jpg', 1080, 440, .5, .55)
    # sombra da capa no verde-escuro da marca (a imagem da capa foi passada para o tom Tiffany, 07/12)
    degrade(216, 270, [(0, 0), (.56, 0), (.78, .6), (1, .85)], (31, 58, 54), 'sombra-capa.png')
    for w, h in ((936, 440), (936, 320), (936, 372)):
        sombra_cartao(w, h)
    seta()
    vaga_capa()
    degrade(216, 34, [(0, .45), (1, 0)], (12, 17, 16), 'sombra-topo.png')
    marcas('slides.html')
    print('ok')
