# Gera instagram/posts/o-que-o-rh-recebe/slides.html (D09, capa C aprovada em 15/12)
import sys
OUT = sys.argv[1]

PESSOA = ('<circle cx="30" cy="13.3" r="13.3"/><path d="M0 39.7A7.5 7.5 0 0 1 7.5 32.2H52.5A7.5 7.5 0 0 1 60 39.7V90'
          'A5.5 5.5 0 0 1 49 90V54A1 1 0 0 0 47 54V156.7A8 8 0 0 1 31 156.7V92.3A1 1 0 0 0 29 92.3V156.7A8 8 0 0 1 13 156.7'
          'V54A1 1 0 0 0 11 54V90A5.5 5.5 0 0 1 0 90Z"/>')

def pessoas(linhas, cols=10, dx=92, dy=190, cor='#9FC5BD'):
    g = []
    for r in range(linhas):
        for c in range(cols):
            g.append(f'<g transform="translate({c*dx} {r*dy})">{PESSOA}</g>')
    return f'<g fill="{cor}">' + ''.join(g) + '</g>'

def svg_pessoas(left, top, width, linhas, cor='#9FC5BD'):
    vw, vh = 888, 157 + (linhas - 1) * 190
    h = round(width * vh / vw, 1)
    return (f'<div class="abs" style="left:{left}px;top:{top}px;width:{width}px;height:{h}px">'
            f'<svg width="{width}" height="{h}" viewBox="0 0 {vw} {vh}">{pessoas(linhas, cor=cor)}</svg></div>')

def icone(d, tam=52):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 48 48" fill="none" stroke="#2F6B64" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round">{d}</svg>')

IC_GRUPO = '<circle cx="17" cy="15" r="6"/><circle cx="33" cy="17" r="5"/><path d="M5 40c0-7 5-12 12-12s12 5 12 12"/><path d="M31 27c6 0 12 4 12 11"/>'
IC_BARRAS = '<path d="M6 42h36"/><path d="M12 42V26"/><path d="M22 42V14"/><path d="M32 42V22"/>'
IC_TEND = '<path d="M6 36l11-11 8 7 17-17"/><path d="M32 15h10v10"/>'
IC_NOME = '<rect x="5" y="10" width="38" height="28" rx="5"/><circle cx="17" cy="22" r="4.5"/><path d="M10 32c1.5-3.5 4-5 7-5s5.5 1.5 7 5"/><path d="M29 20h9M29 27h6"/>'
IC_CONVERSA = '<path d="M8 10h32a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H22l-9 7v-7H8a3 3 0 0 1-3-3V13a3 3 0 0 1 3-3z"/><path d="M14 19h20M14 26h12"/>'
IC_HIST = '<path d="M12 5h17l9 9v26a3 3 0 0 1-3 3H12a3 3 0 0 1-3-3V8a3 3 0 0 1 3-3z"/><path d="M29 5v9h9"/><path d="M15 23h17M15 30h17M15 37h10"/>'
IC_CADEADO = '<rect x="9" y="21" width="30" height="22" rx="4"/><path d="M15 21v-6a9 9 0 0 1 18 0v6"/><path d="M24 30v5"/>'

TOPO = '<div class="topo"><span class="m">fairhealth</span><span class="p">@fairhealth.br</span></div>'

def chave(left, top, width):
    m = width / 2
    return (f'<div class="abs" style="left:{left}px;top:{top}px;width:{width}px;height:48px"><svg width="{width}" height="48" '
            f'viewBox="0 0 {width} 48" fill="none" stroke="#2F6B64" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M2 2V18H{width-2}V2"/><path d="M{m} 18V44"/></svg></div>')

def onda(w, h, cor='#9FC5BD', sw=6, ponto=True):
    # linha de tendência ilustrativa (oscila, sem sugerir resultado)
    sx, sy = w / 760, h / 300
    d = (f'M{40*sx:.0f} {170*sy:.0f}C{100*sx:.0f} {150*sy:.0f} {150*sx:.0f} {196*sy:.0f} {220*sx:.0f} {184*sy:.0f}'
         f'S{330*sx:.0f} {120*sy:.0f} {400*sx:.0f} {140*sy:.0f} {500*sx:.0f} {200*sy:.0f} {570*sx:.0f} {160*sy:.0f} '
         f'{680*sx:.0f} {118*sy:.0f} {720*sx:.0f} {130*sy:.0f}')
    grade = ''.join(f'<path d="M{40*sx:.0f} {y*sy:.0f}H{720*sx:.0f}" stroke="#E6ECEA" stroke-width="2"/>' for y in (70, 130, 190))
    base = f'<path d="M{40*sx:.0f} {250*sy:.0f}H{720*sx:.0f}" stroke="#D5DEDB" stroke-width="2"/>'
    p = f'<circle cx="{720*sx:.0f}" cy="{130*sy:.0f}" r="10" fill="#2F6B64"/>' if ponto else ''
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">{base}{grade}'
            f'<path d="{d}" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round"/>{p}</svg>')

CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#cfcfcf;font-family:var(--font-sans);color:var(--verde-tinta)}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;margin:0 auto 40px;background:var(--creme)}
.slide.tif{background:var(--tiffany)}
.mk{background:var(--tiffany);color:var(--verde-tinta);padding:0 12px;margin:0 -12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.mk2{background:var(--verde-profundo);color:var(--branco);padding:0 12px;margin:0 -12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.abs{position:absolute}
.topo{position:absolute;left:96px;right:96px;top:64px;display:flex;justify-content:space-between;align-items:baseline;color:rgba(31,58,54,.72)}
.topo .m{font:400 30px/1 var(--font-brand)}
.topo .p{font:500 22px/1 var(--font-sans);letter-spacing:.01em}
.tit{font:800 84px/1.08 var(--font-sans);letter-spacing:-.035em}
.apoio{font:400 36px/1.35 var(--font-sans);color:var(--text-muted)}
.apoio b{font-weight:700;color:var(--verde-tinta)}
.txt{font:400 40px/1.4 var(--font-sans);color:var(--text-muted)}
.txt b{font-weight:700;color:var(--verde-tinta)}
.rot3{font:800 20px/1 var(--font-sans);letter-spacing:.1em;text-transform:uppercase;color:var(--detail)}
.tif .rot3{color:var(--verde-tinta)}
.fonte3{position:absolute;left:96px;top:1236px;width:888px;font:500 22px/1.4 var(--font-sans);color:var(--text-muted)}
.tif .fonte3{color:var(--verde-tinta)}
/* folha de relatório (ilustração) */
.folha{position:absolute;background:#fff;border-radius:24px;box-shadow:0 14px 40px rgba(31,58,54,.14);overflow:hidden}
.esq{position:absolute;height:14px;border-radius:7px;background:#E6ECEA}
.cdt{position:absolute;background:var(--menta-clara);border-radius:16px}
.cdt .ic{position:absolute;left:24px;top:24px}
.cdt .lb{position:absolute;left:24px;top:104px;width:210px;font:700 24px/1.25 var(--font-sans);color:var(--verde-tinta)}
.cd{position:absolute;border-radius:28px}
.cd.br{background:#fff;box-shadow:0 14px 40px rgba(31,58,54,.14)}
/* lista do que não entra */
.fio{position:absolute;left:96px;width:888px;height:1.5px;background:rgba(31,58,54,.22)}
.it{position:absolute;left:200px;width:784px;font:700 40px/1.25 var(--font-sans);letter-spacing:-.015em;color:var(--verde-tinta)}
/* jornada */
.mes{position:absolute;width:222px;text-align:center}
.guia{position:absolute;width:1.5px;background:rgba(31,58,54,.28)}
.barra{position:absolute;border-radius:999px}
.fd{background:var(--tiffany);padding:4px 0}
.etapa{position:absolute;font:700 30px/1.2 var(--font-sans);color:var(--verde-tinta)}
.tgs{position:absolute;left:96px;width:888px;display:flex;flex-wrap:wrap;gap:12px}
.tg{position:relative;height:56px;padding:0 24px;border-radius:var(--radius-pill);font:700 24px/52px var(--font-sans);white-space:nowrap;border:2px solid var(--verde-tinta);color:var(--verde-tinta)}
'''

def slide1():
    return f'''<section class="slide" id="s01">
  {TOPO}
  <h1 class="tit abs" style="left:96px;top:160px;width:900px">O que <span class="mk">o RH recebe</span><br>do Escritório<br>do Cuidado?</h1>
  {svg_pessoas(96, 548, 888, 3)}
  {chave(96, 1100, 888)}
  <p class="apoio abs" style="left:96px;top:1172px;width:888px;text-align:center">Indicadores do grupo. <b>Nunca de uma pessoa.</b></p>
</section>'''

def slide2():
    L, T, W = 96, 176, 888
    cards = ''
    for i, (ic, lb) in enumerate([(IC_GRUPO, 'Perfil de saúde<br>do grupo'), (IC_BARRAS, 'Risco por área<br>e faixa etária'),
                                  (IC_TEND, 'Evolução dos<br>indicadores')]):
        cards += (f'<div class="cdt" style="left:{48+i*268}px;top:262px;width:252px;height:204px">'
                  f'<div class="ic">{icone(ic)}</div><p class="lb">{lb}</p></div>')
    barras = ''
    for j, w in enumerate([520, 380, 600, 300]):
        y = 820 + j * 44
        barras += (f'<div class="esq" style="left:48px;top:{y}px;width:150px"></div>'
                   f'<div class="abs" style="left:226px;top:{y-6}px;width:{w}px;height:26px;border-radius:13px;background:var(--menta)"></div>')
    return f'''<section class="slide tif" id="s02">
  {TOPO}
  <div class="abs" style="left:132px;top:144px;width:816px;height:1040px;border-radius:24px;background:rgba(255,255,255,.45)"></div>
  <div class="folha" style="left:{L}px;top:{T}px;width:{W}px;height:1024px">
    <p class="rot3 abs" style="left:48px;top:52px">Exemplo de relatório</p>
    <p class="abs" style="left:48px;top:90px;font:800 56px/1.1 var(--font-sans);letter-spacing:-.03em">Visão geral do grupo</p>
    {svg_pessoas(620, 40, 220, 1)}
    <div class="esq" style="left:48px;top:186px;width:560px"></div>
    <div class="esq" style="left:48px;top:214px;width:400px"></div>
    {cards}
    <div class="abs" style="left:48px;top:498px;width:792px;height:280px;border-radius:16px;background:var(--off-white)"></div>
    <div class="abs" style="left:48px;top:498px;width:792px;height:280px">{onda(792, 280)}</div>
    {barras}
  </div>
  <p class="fonte3">Ilustração, sem dados reais.</p>
</section>'''

def slide3():
    return f'''<section class="slide" id="s03">
  {TOPO}
  <h2 class="tit abs" style="left:96px;top:160px;width:888px">O que <span class="mk">entra</span></h2>
  <p class="txt abs" style="left:96px;top:290px;width:888px">Tendências de saúde do grupo, <b>anonimizadas<br>e agregadas</b>, no painel fairdata.</p>
  {svg_pessoas(96, 500, 888, 2)}
  {chave(96, 872, 888)}
  <div class="cd br" style="left:72px;top:944px;width:936px;height:250px"></div>
  <p class="rot3 abs" style="left:124px;top:984px">Tendências do grupo</p>
  <div class="abs" style="left:112px;top:1014px;width:856px;height:160px">{onda(856, 160, sw=5)}</div>
</section>'''

def slide4():
    itens = [(IC_NOME, 'O nome'), (IC_CONVERSA, 'O que foi conversado no atendimento'), (IC_HIST, 'O histórico de cada pessoa')]
    linhas = ''
    for i, (ic, t) in enumerate(itens):
        y = 352 + i * 150
        linhas += (f'<div class="fio" style="top:{y}px"></div>'
                   f'<div class="abs" style="left:96px;top:{y+43}px">{icone(ic, 64)}</div>'
                   f'<p class="it" style="top:{y+50}px">{t}</p>')
    linhas += f'<div class="fio" style="top:{352+3*150}px"></div>'
    return f'''<section class="slide" id="s04">
  {TOPO}
  <h2 class="tit abs" style="left:96px;top:160px;width:888px">O que <span class="mk">não</span> entra</h2>
  {linhas}
  <div class="cd br" style="left:72px;top:900px;width:936px;height:260px"></div>
  <div class="abs" style="left:124px;top:966px;width:128px;height:128px;border-radius:64px;background:var(--tiffany)"></div>
  <div class="abs" style="left:156px;top:998px">{icone(IC_CADEADO, 64)}</div>
  <p class="abs" style="left:292px;top:978px;width:660px;font:800 52px/1.12 var(--font-sans);letter-spacing:-.03em;color:var(--verde-tinta)">Isso fica com<br>quem atende.</p>
</section>'''

def slide5():
    x0, col = 96, 222
    meses = ''.join(f'<p class="rot3 mes" style="left:{x0+i*col}px;top:520px">{i+1}º mês</p>' for i in range(4))
    guias = ''.join(f'<div class="guia" style="left:{x0+i*col}px;top:566px;height:590px"></div>' for i in range(5))
    tags = ('<div class="tgs" style="top:874px">' +
            ''.join(f'<span class="tg">{t}</span>' for t in ('Medicina do Estilo de Vida', 'bioimpedância', 'smartwatch')) + '</div>')
    return f'''<section class="slide tif" id="s05">
  {TOPO}
  <h2 class="tit abs" style="left:96px;top:160px;width:888px">Ao longo do<br>programa de <span class="mk2">4 meses</span></h2>
  {meses}
  {guias}
  <p class="etapa" style="left:96px;top:606px"><span class="fd">Diagnóstico integrado do grupo</span></p>
  <div class="barra" style="left:96px;top:660px;width:222px;height:28px;background:#fff"></div>
  <div class="barra" style="left:96px;top:770px;width:888px;height:80px;background:var(--verde-profundo)"></div>
  <p class="abs" style="left:136px;top:790px;font:800 34px/1.2 var(--font-sans);letter-spacing:-.01em;color:#fff">Escritório do Cuidado</p>
  {tags}
  <p class="etapa" style="left:384px;top:1024px;width:600px;text-align:right"><span class="fd">Mensuração dos indicadores</span></p>
  <div class="barra" style="left:762px;top:1078px;width:222px;height:28px;background:#fff"></div>
</section>'''

def slide6():
    return f'''<section class="slide" id="s06">
  {TOPO}
  {svg_pessoas(96, 200, 444, 1)}
  <h2 class="abs" style="left:96px;top:340px;width:888px;font:800 72px/1.12 var(--font-sans);letter-spacing:-.035em;color:var(--verde-tinta)">Com isso, o RH escolhe<br>onde agir com base<br>em <span class="mk">evidência</span>, e não<br>em suposição.</h2>
  <div class="fio" style="top:820px"></div>
  <p class="abs" style="left:96px;top:876px;width:660px;font:800 52px/1.14 var(--font-sans);letter-spacing:-.03em;color:var(--verde-profundo)">Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.</p>
  <img class="abs" src="../../marca/design-system/assets/Logos/logo-circulo.png" alt="fairhealth" style="left:834px;top:884px;width:150px;height:auto">
</section>'''

html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>O que o RH recebe · carrossel</title>
<!-- D09, Instagram 21/12. Texto v2 (14/12) em conteudo_posts_dezembro.py; capa C aprovada pela Nina em 15/12
     (capas.html). Mesmo sistema do D07: Onest, creme, Tiffany nos slides 2 e 5. A folha do slide 2 é ilustração,
     sem números. Gerado por gera_slides.py (nesta pasta): python3 gera_slides.py slides.html -->
<link rel="stylesheet" href="../../marca/design-system/tokens.css">
<style>{CSS}</style>
</head>
<body>
{slide1()}
{slide2()}
{slide3()}
{slide4()}
{slide5()}
{slide6()}
</body>
</html>
'''
open(OUT, 'w').write(html)
