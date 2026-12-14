"""Gera a versão do Canva do carrossel de 18/12 (felicidade), toda editável.

Uso (da raiz do repositório):
    python3 instagram/posts/felicidade-colaboradores/canva.py

O que faz:
- canva/: fotos recortadas no enquadramento do slide (o Canva ignora object-position), os degradês e as sombras dos
  cartões em PNG (o Canva ignora linear-gradient e box-shadow);
- canva-src.html: o slides.html achatado (instagram/ferramentas/achatar.mjs): textos em caixas de texto, pílulas,
  marca-textos, cartões e fios em formas lisas; os pictogramas entram como SVG dentro de div posicionado (gráfico
  editável no Canva), os 100 pontos da grade como círculos (formas) e as tags em contorno como duas formas;
- canva.html: o canva-src.html autocontido (instagram/ferramentas/canva.mjs), para importar pelo endereço raw.
"""
import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[3]
POST = Path(__file__).resolve().parent
CANVA = POST / 'canva'
BANCO = RAIZ / 'instagram/marca/fotos-banco'
HEX = {'tiffany': '#9FC5BD', 'menta-clara': '#DDEFEA', 'menta': '#BFE0D9', 'lente': '#5FA89A',
       'verde-profundo': '#2F6B64', 'verde-tinta': '#1F3A36', 'branco': '#FFFFFF'}


def recorte(nome, w, h, py, saida):
    """Recorta a foto como object-fit:cover com object-position 50% py%."""
    im = Image.open(BANCO / nome).convert('RGB')
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = round((im.height - h) * py / 100)
    im.crop((x, y, x + w, y + h)).save(CANVA / saida, quality=86, optimize=True)


def degrade(w, h, cor, paradas, saida):
    """Degradê vertical de uma cor com alfa variável; paradas = [(posição 0 a 1, alfa)]."""
    im = Image.new('RGBA', (w, h))
    px = im.load()
    for y in range(h):
        t = y / (h - 1)
        for (p0, a0), (p1, a1) in zip(paradas, paradas[1:]):
            if p0 <= t <= p1:
                a = a0 + (a1 - a0) * ((t - p0) / (p1 - p0) if p1 > p0 else 0)
                break
        for x in range(w):
            px[x, y] = (*cor, round(a * 255))
    im.save(CANVA / saida, optimize=True)


def sombra(w, h, saida, folga=80):
    """Sombra do cartão branco (shadow-card: 0 14px 40px rgba(31,58,54,.14)), com folga em volta."""
    im = Image.new('RGBA', (w + 2 * folga, h + 2 * folga), (31, 58, 54, 0))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((folga, folga + 14, folga + w, folga + 14 + h), 28, fill=round(.14 * 255))
    im.putalpha(m.filter(ImageFilter.GaussianBlur(20)))
    im.save(CANVA / saida, optimize=True)


def medir(seletor):
    """Retângulos (relativos ao slide) dos elementos do seletor, no slides.html."""
    js = f"""
const pw=require('playwright');(async()=>{{const b=await pw.chromium.launch();const p=await b.newPage();
await p.goto('file://{POST / 'slides.html'}');await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>[...document.querySelectorAll({json.dumps(seletor)})].map(e=>{{const s=e.closest('section').getBoundingClientRect(),
q=e.getBoundingClientRect();return{{id:e.closest('section').id,x:q.left-s.left,y:q.top-s.top,w:q.width,h:q.height}}}}));
console.log(JSON.stringify(r));await b.close();}})();"""
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)


def svg_do_slide(html, sid, left):
    """O <svg> do slide sid na posição left, com as cores dos tokens resolvidas, dentro de um div posicionado."""
    sec = html[html.index(f'id="{sid}"'):]
    m = re.search(r'<svg class="abs" style="left:%dpx;top:(\d+)px" width="(\d+)" height="(\d+)"([^>]*)>(.*?)</svg>' % left, sec, re.S)
    top, w, h, resto, corpo = m.groups()
    corpo = re.sub(r'var\(--([a-z-]+)\)', lambda c: HEX[c.group(1)], corpo)
    return (f'  <div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<svg width="{w}" height="{h}"{resto}>{corpo}</svg></div>\n')


def main():
    CANVA.mkdir(exist_ok=True)
    recorte('sorriso2.jpg', 1080, 1350, 18, 'foto-capa.jpg')
    recorte('sono-limpa.jpg', 1080, 640, 45, 'foto-sono.jpg')
    degrade(1080, 1350, (31, 58, 54), [(0, .38), (.15, 0), (.47, 0), (.60, .62), (.72, .9), (1, .95)], 'degrade-capa.png')
    degrade(1080, 640, (159, 197, 189), [(0, 0), (.58, 0), (1, 1)], 'degrade-sono.png')
    sombra(936, 360, 'sombra-936x360.png')
    sombra(444, 400, 'sombra-444x400.png')

    html = (POST / 'slides.html').read_text()
    # cópia para o achatar: a capa como foto de fundo (cores sem mistura com o creme) e as tags em contorno sem borda
    # (a borda entra depois como forma)
    base = html.replace('<section class="slide claro" id="s01">',
                        '<section class="slide claro" id="s01" style="background-image:linear-gradient(#0000,#0000)">')
    base = base.replace('.tg.ct{background:transparent;border:2px solid var(--verde-tinta);line-height:52px;box-sizing:border-box}',
                        '.tg.ct{background:transparent;border:none;line-height:56px}')
    (POST / '.canva-base.html').write_text(base)
    vagas = {
        's01': [{'sel': 'img', 'src': 'canva/foto-capa.jpg', 'alt': 'Colaboradora sorrindo no escritório', 'z': 0},
                {'sel': "div[style*='linear-gradient']", 'src': 'canva/degrade-capa.png', 'z': 1}],
        's05': [{'sel': 'img', 'src': 'canva/foto-sono.jpg', 'alt': 'Mulher dormindo', 'z': 0},
                {'sel': "div[style*='linear-gradient']", 'src': 'canva/degrade-sono.png', 'z': 1}],
    }
    (POST / '.canva-vagas.json').write_text(json.dumps(vagas))
    subprocess.run(['node', 'instagram/ferramentas/achatar.mjs', str(POST / '.canva-base.html'), str(POST / 'canva-src.html'),
                    str(POST / '.canva-vagas.json')], cwd=RAIZ, check=True)
    (POST / '.canva-base.html').unlink()
    (POST / '.canva-vagas.json').unlink()

    src = (POST / 'canva-src.html').read_text()
    # o tamanho do slide (no slides.html ele está no <style> que o achatar não leva)
    src = src.replace('<style>body{margin:0}.slide{margin:0 0 40px}</style>',
                      '<style>body{margin:0}.slide{position:relative;overflow:hidden;width:1080px;height:1350px;margin:0 0 40px}</style>')
    # texto das tags: o Canva ignora o line-height de 56 px e encosta o texto no alto da pílula; vai com 1.2 e o top
    # calculado para ficar no meio
    src = re.sub(r'top:([\d.]+)px;([^"]*?)font-size:24px;([^"]*?)line-height:56px',
                 lambda m: f'top:{round(float(m[1]) + (56 - 24 * 1.2) / 2, 1)}px;{m[2]}font-size:24px;{m[3]}line-height:1.2', src)
    # só o nome da fonte (sem as alternativas), para o Canva achar a fonte pelo nome
    src = src.replace('font-family:Onest, system-ui, sans-serif', 'font-family:Onest')
    src = src.replace('font-family:Sniglet, Onest, system-ui, sans-serif', 'font-family:Sniglet')
    # rótulos em caixa-alta no próprio texto (o Canva não aplica text-transform)
    src = re.sub(r'(<p style="[^"]*text-transform:uppercase[^"]*">)([^<]*)(</p>)', lambda m: m[1] + m[2].upper() + m[3], src)

    def antes_do_texto(sid, bloco):
        nonlocal src
        i = src.index(f'id="{sid}"')
        j = src.index('  <p ', i)
        src = src[:j] + bloco + src[j:]

    def depois_da_abertura(sid, bloco):
        nonlocal src
        i = src.index('>\n', src.index(f'id="{sid}"')) + 2
        src = src[:i] + bloco + src[i:]

    img = lambda arq, x, y, w, h: f'  <img src="canva/{arq}" alt="" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">\n'
    forma = lambda x, y, w, h, cor, raio: (f'  <div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
                                           f'background:{cor};border-radius:{raio}"></div>\n')
    # sombras dos cartões brancos, embaixo de tudo
    depois_da_abertura('s03', img('sombra-936x360.png', 72 - 80, 592 - 80, 936 + 160, 360 + 160))
    depois_da_abertura('s04', img('sombra-444x400.png', 72 - 80, 552 - 80, 444 + 160, 400 + 160)
                       + img('sombra-444x400.png', 564 - 80, 552 - 80, 444 + 160, 400 + 160))
    # pictogramas: SVG em div posicionado
    antes_do_texto('s03', svg_do_slide(html, 's03', 850))
    antes_do_texto('s04', svg_do_slide(html, 's04', 838))
    # grade de pontos do slide 3: 100 círculos (formas); o 13º, com 80% em Tiffany, vai como SVG
    k = 264 / 366
    pontos = ''
    for i in range(100):
        x = round(696 + ((i % 10) * 36 + 3) * k, 1)
        y = round(636 + ((i // 10) * 36 + 3) * k, 1)
        d = round(28 * k, 1)
        if i == 12:
            pontos += (f'  <div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px"><svg width="{d}" height="{d}" '
                       f'viewBox="0 0 28 28"><circle cx="14" cy="14" r="14" fill="{HEX["menta-clara"]}"/>'
                       f'<path d="M22.4 2.8A14 14 0 1 0 22.4 25.2Z" fill="{HEX["tiffany"]}"/></svg></div>\n')
        else:
            pontos += forma(x, y, d, d, HEX['tiffany'] if i < 12 else HEX['menta-clara'], '50%')
    antes_do_texto('s03', pontos)
    # tags em contorno do slide 5: forma verde-tinta e, por dentro, forma Tiffany (borda de 2 px)
    tags = ''
    for r in medir('#s05 .tg.ct'):
        x, y, w, h = (round(r[c], 1) for c in 'xywh')
        tags += forma(x, y, w, h, HEX['verde-tinta'], '999px') + forma(x + 2, y + 2, round(w - 4, 1), h - 4, HEX['tiffany'], '999px')
    antes_do_texto('s05', tags)
    (POST / 'canva-src.html').write_text(src)
    subprocess.run(['node', 'instagram/ferramentas/canva.mjs', str(POST / 'canva-src.html'), str(POST / 'canva.html')], cwd=RAIZ, check=True)


if __name__ == '__main__':
    main()
