"""Prepara a capa do carrossel de 07/12 (sono): recorta a foto de banco (sono-limpa.jpg, Licença Unsplash) em 1080 x 1350
e gera o degradê no verde da marca (o mesmo de 25/11 e 27/11) como PNG por cima da foto (o Canva não lê degradê de CSS).
Uso: python3 instagram/posts/sono-nota/gerar.py [posição x 0-1] [posição y 0-1]"""
import sys
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).parent
RAIZ = AQUI.parent.parent.parent
px = float(sys.argv[1]) if len(sys.argv) > 1 else .3
py = float(sys.argv[2]) if len(sys.argv) > 2 else .5
W, H = 1080, 1350
im = Image.open(RAIZ / 'instagram/marca/fotos-banco/sono-limpa.jpg').convert('RGB')
w, h = im.size
k = max(W / w, H / h)
cw, ch = W / k, H / k
x0, y0 = (w - cw) * px, (h - ch) * py
im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.LANCZOS).save(AQUI / 'fotos/capa.jpg', quality=88)
g = Image.new('RGBA', (216, 270))
p = g.load()
for y in range(270):
    t = y / 269
    a = 0 if t <= .40 else (.62 * (t - .40) / .22 if t <= .62 else (.62 + .33 * (t - .62) / .22 if t <= .84 else .95))
    for x in range(216):
        p[x, y] = (47, 107, 100, round(a * 255))
g.save(AQUI / 'fotos/degrade.png', optimize=True)
print('ok', px, py)
