from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def rgb(r, g, b):
    return RGBColor(r, g, b)

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for shd in tcPr.findall(qn('w:shd')):
        tcPr.remove(shd)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_margin(cell, top=0, bottom=0, left=0, right=0):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for m in tcPr.findall(qn('w:tcMar')):
        tcPr.remove(m)
    tcMar = OxmlElement('w:tcMar')
    for side, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{side}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_width(cell, width_dxa):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for w in tcPr.findall(qn('w:tcW')):
        tcPr.remove(w)
    tcW = OxmlElement('w:tcW')
    tcW.set(qn('w:w'), str(width_dxa))
    tcW.set(qn('w:type'), 'dxa')
    tcPr.append(tcW)

def set_cell_valign(cell, align='top'):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for v in tcPr.findall(qn('w:vAlign')):
        tcPr.remove(v)
    vAlign = OxmlElement('w:vAlign')
    vAlign.set(qn('w:val'), align)
    tcPr.append(vAlign)

def no_borders(table):
    tbl = table._tbl
    tblPr = tbl.find(qn('w:tblPr'))
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)
    for b in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(b)
    tblBorders = OxmlElement('w:tblBorders')
    for name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        b = OxmlElement(f'w:{name}')
        b.set(qn('w:val'), 'none')
        tblBorders.append(b)
    tblPr.append(tblBorders)

def set_table_width(table, width_dxa):
    tbl = table._tbl
    tblPr = tbl.find(qn('w:tblPr'))
    for w in tblPr.findall(qn('w:tblW')):
        tblPr.remove(w)
    tblW = OxmlElement('w:tblW')
    tblW.set(qn('w:w'), str(width_dxa))
    tblW.set(qn('w:type'), 'dxa')
    tblPr.append(tblW)

def cell_top_border(cell, color='1B3A5C', size='16'):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for b in tcPr.findall(qn('w:tcBorders')):
        tcPr.remove(b)
    tcBorders = OxmlElement('w:tcBorders')
    top = OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), size)
    top.set(qn('w:color'), color)
    tcBorders.append(top)
    tcPr.append(tcBorders)

TITLE_C = rgb(27, 58, 92)
TEXT_C  = rgb(60, 60, 60)
PRMT_C  = rgb(35, 35, 35)
COL_W   = 5100   # each column in dxa (~9cm)
TOTAL_W = COL_W * 2

def add_section(cell, title, desc, prompts, is_first=False):
    if is_first:
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
    else:
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(title)
    r.bold = True; r.font.size = Pt(8.5)
    r.font.color.rgb = TITLE_C; r.font.name = 'Calibri'

    pd = cell.add_paragraph()
    pd.paragraph_format.space_before = Pt(0)
    pd.paragraph_format.space_after = Pt(4)
    rd = pd.add_run(desc)
    rd.font.size = Pt(8); rd.font.name = 'Calibri'; rd.font.color.rgb = TEXT_C

    # Prompt box as nested 1-col table
    inner = cell.add_table(rows=1, cols=1)
    no_borders(inner)
    set_table_width(inner, COL_W - 160)
    ic = inner.rows[0].cells[0]
    set_cell_bg(ic, 'EDF2F8')
    set_cell_margin(ic, top=70, bottom=70, left=130, right=80)

    for i, prompt in enumerate(prompts):
        pp = ic.paragraphs[0] if i == 0 else ic.add_paragraph()
        pp.paragraph_format.space_before = Pt(0)
        pp.paragraph_format.space_after = Pt(1.5)
        pp.paragraph_format.left_indent = Cm(0.38)
        pp.paragraph_format.first_line_indent = Cm(-0.38)
        rp = pp.add_run(f'→  {prompt}')
        rp.font.size = Pt(7.5); rp.font.name = 'Calibri'
        rp.font.italic = True; rp.font.color.rgb = PRMT_C

# ── DOCUMENT ──────────────────────────────────────────────────────────────────
doc = Document()
sec = doc.sections[0]
sec.page_width  = Cm(21)
sec.page_height = Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.5)
sec.top_margin  = sec.bottom_margin = Cm(1.5)

style = doc.styles['Normal']
style.font.name = 'Calibri'; style.font.size = Pt(9)
style.paragraph_format.space_before = style.paragraph_format.space_after = Pt(0)

# ── MAIN TABLE (3 rows x 2 cols) ──────────────────────────────────────────────
tbl = doc.add_table(rows=3, cols=2)
no_borders(tbl)
set_table_width(tbl, TOTAL_W)

# ── ROW 0 — HEADER ────────────────────────────────────────────────────────────
r0 = tbl.rows[0]
hdr = r0.cells[0].merge(r0.cells[1])
set_cell_width(hdr, TOTAL_W)
set_cell_bg(hdr, '1B3A5C')
set_cell_margin(hdr, top=170, bottom=120, left=220, right=220)

p1 = hdr.paragraphs[0]
p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p1.paragraph_format.space_before = Pt(0); p1.paragraph_format.space_after = Pt(3)
r = p1.add_run('Sistema Multi-Agente Claude + Obsidian')
r.bold = True; r.font.size = Pt(18); r.font.name = 'Calibri'
r.font.color.rgb = rgb(255, 255, 255)

p2 = hdr.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p2.paragraph_format.space_before = Pt(0); p2.paragraph_format.space_after = Pt(0)
r2 = p2.add_run('Guía de referencia rápida')
r2.font.size = Pt(9); r2.font.name = 'Calibri'
r2.font.color.rgb = rgb(175, 210, 242)

# ── ROW 1 — BODY ──────────────────────────────────────────────────────────────
r1  = tbl.rows[1]
lft = r1.cells[0]
rgt = r1.cells[1]

for cell, ml, mr in [(lft, 0, 150), (rgt, 150, 0)]:
    set_cell_width(cell, COL_W)
    set_cell_margin(cell, top=150, bottom=60, left=ml, right=mr)
    set_cell_valign(cell, 'top')

add_section(lft,
    '1.  CHATS ESPECIALIZADOS',
    'Cada chat conoce su rol desde que lo abrís. No hace falta explicarle el proyecto desde cero.',
    ['"Analizá [tema] y decime qué encontrás."',
     '"¿Qué problemas conocidos tenés registrados?"',
     '"Revisá inconsistencias en [componente]."'],
    is_first=True)

add_section(lft,
    '2.  OBSIDIAN — MEMORIA DEL PROYECTO',
    'La conversación es la memoria de trabajo. Obsidian es la de largo plazo: todo lo que Claude aprende queda disponible en la próxima sesión.',
    ['"Leé lo que tenemos sobre [tema] y resumímelo."',
     '"Anotá esto en el vault: [información]."',
     '"Antes de responder, revisá si tenemos algo sobre esto."'])

add_section(lft,
    '3.  HUB NOTES — NOTAS COMPARTIDAS',
    'Las notas más importantes del proyecto. Todos las leen; nadie las edita directamente. Cada chat deja contribuciones y un ensamblador las integra.',
    ['"Contribuí a la nota de arquitectura con lo que definimos."',
     '"¿Qué dice el estado del proyecto?"',
     '"Agregá este término al glosario."'])

add_section(rgt,
    '4.  INTERCOMS — CÓMO SE HABLAN LOS CHATS',
    'Cuando un chat necesita al otro, le manda un mensaje solo. No hace falta copiar y pegar nada entre ventanas.',
    ['"Mandá esto a [chat]: [información]."',
     '"¿Tenés mensajes pendientes en tu inbox?"',
     '"Avisale a [chat] que [situación]."'],
    is_first=True)

add_section(rgt,
    '5.  /loop 60s — MODO AUTOMÁTICO',
    'Activá el loop y el chat trabaja solo: revisa su bandeja, procesa mensajes y responde cada 60 segundos.',
    ['Escribí /loop 60s para activarlo.',
     'Escribí cualquier cosa para detenerlo.',
     '"Actualizá tu status con lo que hiciste."'])

# ── ROW 2 — FOOTER ────────────────────────────────────────────────────────────
r2  = tbl.rows[2]
ftr = r2.cells[0].merge(r2.cells[1])
set_cell_width(ftr, TOTAL_W)
set_cell_bg(ftr, 'EBF4FB')
set_cell_margin(ftr, top=120, bottom=120, left=220, right=220)
cell_top_border(ftr, '1B3A5C', '16')

pft = ftr.paragraphs[0]
pft.paragraph_format.space_before = Pt(0); pft.paragraph_format.space_after = Pt(4)
rft = pft.add_run('Cómo empezar cada sesión')
rft.bold = True; rft.font.size = Pt(8.5); rft.font.name = 'Calibri'
rft.font.color.rgb = TITLE_C

for fp in [
    '"Antes de arrancar, leé el estado del proyecto y decime en qué punto estamos."',
    '"Revisá si llegaron mensajes nuevos y si hay algo urgente."',
    '"Antes de terminar, actualizá tu status con lo que hiciste y qué queda pendiente."',
]:
    pfp = ftr.add_paragraph()
    pfp.paragraph_format.space_before = Pt(0); pfp.paragraph_format.space_after = Pt(1.5)
    pfp.paragraph_format.left_indent = Cm(0.4)
    rfp = pfp.add_run(f'→  {fp}')
    rfp.font.size = Pt(8); rfp.font.name = 'Calibri'
    rfp.font.italic = True; rfp.font.color.rgb = PRMT_C

# ── SAVE ──────────────────────────────────────────────────────────────────────
OUT = r'C:\Users\Mariano Sorbo\Documents\Claude Chat Intercom Agent\Guia_Sistema_Multiagente.docx'
doc.save(OUT)
print(f'Guardado: {OUT}')
