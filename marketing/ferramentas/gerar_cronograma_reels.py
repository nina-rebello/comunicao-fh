# Planilha só dos Reels, com o roteiro cena a cena e as colunas de gravação e edição (pedido da Nina, 10/12).
# Mantém as 9 colunas do modelo simples (Semana ... Legenda, nessa ordem, uma aba só, Arial 10, cabeçalho Tiffany)
# e acrescenta, depois delas, as colunas de detalhe do reel.
# Uso: python3 marketing/ferramentas/gerar_cronograma_reels.py <saida.xlsx> <conteudo.py> [dia/mês inicial dd/mm]
#   dezembro: python3 marketing/ferramentas/gerar_cronograma_reels.py marketing/Cronograma_Reels_02-12_a_30-12.xlsx marketing/ferramentas/conteudo_posts_dezembro.py
import datetime as dt, math, runpy, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

saida, fonte = sys.argv[1], sys.argv[2]
C = runpy.run_path(fonte)
DIAS = ['segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado', 'domingo']
fino = Side(style='thin', color='C9D6D2')
BORDA = Border(left=fino, right=fino, top=fino, bottom=fino)
ESP_PADRAO = 'Reel 9:16 (1080 × 1920), 30 a 45 s, texto na tela desde o 1º quadro, legendas sempre. Capa 4:5 para a grade.'

def roteiro_detalhado(p):
    cenas = []
    for parte, tela, fala, visual, obs in p['roteiro']:
        if parte.lower().startswith('direção visual'):
            cenas.append('DIREÇÃO VISUAL: ' + tela.replace('\n', ' '))
            continue
        linhas = [parte]
        if tela.strip():
            linhas.append('TELA: ' + tela.replace('\n', ' / '))
        if fala.strip():
            linhas.append('FALA: ' + fala.replace('\n', ' / '))
        if visual.strip():
            linhas.append('VISUAL: ' + visual)
        if obs.strip():
            linhas.append('OBS: ' + obs)
        cenas.append('\n'.join(linhas))
    return '\n\n'.join(cenas)

def gancho_objetivo(p):
    partes = []
    for rot, k in (('Gancho', 'gancho'), ('Objetivo', 'objetivo'), ('Inspiração', 'inspiracao'), ('Chamada', 'cta')):
        if p.get(k):
            partes.append(f'{rot}: {p[k]}')
    return '\n'.join(partes)

cols = [('Semana', 8), ('Data', 11), ('Dia', 10), ('Bloco', 17), ('Formato', 9), ('Título', 32), ('Subtítulo', 36),
        ('Roteiro (cena a cena ou slide a slide)', 120), ('Legenda', 70),
        ('Status', 30), ('Quem grava e edita', 24), ('Especificação técnica', 36), ('Gancho, objetivo e chamada', 40),
        ('Fontes e dados', 44), ('Validar antes de gravar e publicar', 44)]
wb = Workbook()
ws = wb.active
ws.title = 'Programação'
for j, (nome, w) in enumerate(cols, 1):
    c = ws.cell(row=1, column=j, value=nome)
    c.font, c.fill, c.border = Font(name='Arial', size=10, bold=True, color='1F3A36'), PatternFill('solid', fgColor='96C5BD'), BORDA
    c.alignment = Alignment(wrap_text=True, vertical='center')
    ws.column_dimensions[c.column_letter].width = w
ws.row_dimensions[1].height = 30
reels = sorted([p for p in C['POSTS'] if p['fmt'] == 'Reel'], key=lambda p: p['data'])
ini = min(p['data'] for p in reels)
ini = ini - dt.timedelta(days=ini.weekday())
for i, p in enumerate(reels, 2):
    vals = [p.get('semana', (p['data'] - ini).days // 7 + 1), p['data'], DIAS[p['data'].weekday()], p['bloco'], p['fmt'], p['titulo'], p['sub'],
            roteiro_detalhado(p), p['legenda'], p.get('status', ''), p.get('resp', ''), p.get('espec') or ESP_PADRAO,
            gancho_objetivo(p), p.get('fonte', ''), p.get('validar', '')]
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=i, column=j, value=v)
        c.font, c.border = Font(name='Arial', size=10, color='1F3A36'), BORDA
        c.alignment = Alignment(wrap_text=True, vertical='top', horizontal='center' if j in (1, 2, 3) else None)
        if j == 2:
            c.number_format = 'DD/MM/YYYY'
    ws.cell(row=i, column=5).fill = PatternFill('solid', fgColor='96C5BD')
    ws.cell(row=i, column=6).font = Font(name='Arial', size=10, bold=True, color='1F3A36')
    n = max(sum(max(1, math.ceil(len(par) / (w * 1.15))) for par in str(v).split('\n')) for v, (_, w) in zip(vals, cols))
    ws.row_dimensions[i].height = min(409, n * 13 + 6)
ws.freeze_panes = 'A2'
ws.auto_filter.ref = f'A1:{ws.cell(row=1, column=len(cols)).column_letter}{len(reels) + 1}'
wb.save(saida)
print('ok', saida, len(reels), 'reels')
