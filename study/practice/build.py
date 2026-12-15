from dataclasses import dataclass, field
from html import escape
from pathlib import Path
from urllib.parse import quote

import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, KeepTogether, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)

TMP = Path(__file__).resolve().parent
OUT = TMP.parent / 'ES3063_Comprehensive_Final_Computational_Practice.pdf'
FONT_DIR = Path(matplotlib.get_data_path()) / 'fonts' / 'ttf'
for name, filename in [
    ('Sans', 'DejaVuSans.ttf'), ('SansBold', 'DejaVuSans-Bold.ttf'),
    ('SerifBold', 'DejaVuSerif-Bold.ttf'),
]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='SansBold')

INK = colors.HexColor('#162744')
MUTED = colors.HexColor('#485A6F')
TEAL = colors.HexColor('#12655D')
BORDER = colors.HexColor('#CFDBE4')
PALE = colors.HexColor('#EEF5F5')
GOLD = colors.HexColor('#89501D')
WHITE = colors.white
WIDTH, HEIGHT = letter
MARGIN = 51
BODY_W = WIDTH - 2 * MARGIN

def style(name, **overrides):
    opts = dict(fontName='Sans', fontSize=10, leading=15, textColor=INK,
                alignment=TA_LEFT, spaceAfter=0, allowWidows=0, allowOrphans=0)
    opts.update(overrides)
    return ParagraphStyle(name, **opts)

STYLES = {
    'kicker': style('kicker', fontName='SansBold', fontSize=9, leading=12, textColor=TEAL, spaceAfter=7),
    'title': style('title', fontName='SerifBold', fontSize=30, leading=35, spaceAfter=9),
    'lede': style('lede', fontSize=10, leading=15, textColor=MUTED, spaceAfter=12),
    'group': style('group', fontName='SerifBold', fontSize=16.7, leading=21, spaceBefore=8, spaceAfter=5),
    'chapter': style('chapter', fontName='SansBold', fontSize=8.5, leading=11, textColor=TEAL, spaceBefore=12, spaceAfter=0),
    'question': style('question', fontName='SansBold', fontSize=10.5, leading=14, spaceAfter=4),
    'body': style('body', fontSize=10, leading=14.7),
    'step': style('step', fontSize=9.7, leading=14.4, leftIndent=15, firstLineIndent=-15, spaceAfter=3.5),
    'small': style('small', fontSize=8.5, leading=13, textColor=MUTED),
    'table': style('table', fontSize=9, leading=13),
    'range': style('range', fontName='SansBold', fontSize=8.5, leading=13, textColor=TEAL),
}

@dataclass
class Problem:
    number: int
    title: str
    past_exam: str
    prompt: str = ''
    steps: list[str] = field(default_factory=list)

@dataclass
class Group:
    title: str
    chapter: str
    problems: list[Problem] = field(default_factory=list)

groups = []
count = 0
for raw in (TMP / 'problems.txt').read_text().splitlines():
    line = raw.strip()
    if line.startswith('## '):
        title, chapter = line[3:].split(' | ')
        groups.append(Group(title, chapter))
    elif line.startswith('@ '):
        count += 1
        title = line[2:]
        tag = ''
        if title.endswith((' [E1]', ' [E2]', ' [E3]')):
            title, tag = title.rsplit(' [', 1)
            tag = tag[:2].replace('E', 'Exam ')
        groups[-1].problems.append(Problem(count, title, tag))
    elif line.startswith('> '):
        groups[-1].problems[-1].steps.append(line[2:])
    elif line:
        assert not groups[-1].problems[-1].prompt, line
        groups[-1].problems[-1].prompt = line
assert count == 40 and all(p.prompt and p.steps for g in groups for p in g.problems)

def rich(text):
    # Translate nested, explicitly marked equation indices into PDF typography.
    def read(start, nested=False):
        result = []
        index = start
        while index < len(text):
            letter = text[index]
            if letter == '}' and nested:
                return ''.join(result), index + 1
            if text[index:index+2] in ('_{', '^{'):
                tag = 'sub' if letter == '_' else 'super'
                inside, index = read(index+2, True)
                result.append(f'<{tag}>{inside}</{tag}>')
            else:
                result.append(escape(letter))
                index += 1
        assert not nested, text
        return ''.join(result), index
    return read(0)[0]

def para(text, kind='body', markup=False):
    return Paragraph(text if markup else rich(text), STYLES[kind])

def fig_setup(figsize):
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9.5, 'axes.labelcolor': '#162744',
                         'xtick.color': '#485A6F', 'ytick.color': '#485A6F', 'axes.edgecolor': '#8092A8'})
    fig, ax = plt.subplots(figsize=figsize)
    ax.spines[['top', 'right']].set_visible(False)
    ax.tick_params(length=3)
    return fig, ax

fig, ax = fig_setup((5.5, 1.7))
ax.set_xlim(-.55, 1.35)
ax.set_ylim(-.04, 1.02)
ax.plot([-.55, 0, 0, .7, .7, 1.35], [0, 0, .85, .85, .10, .10], color='#12655D', linewidth=2.1)
ax.axhline(.35, color='#89501D', linestyle='--', linewidth=1.2)
ax.text(1.30, .39, 'E = 0.35 eV', ha='right', color='#89501D', fontsize=8)
for x, label in [(-.25, 'I'), (.35, 'II'), (1.00, 'III')]:
    ax.text(x, .925, label, ha='center', va='center', color='#485A6F', fontsize=8)
ax.set_xticks([0, .7], ['0', '0.70'])
ax.set_yticks([0, .1, .85], ['0', '0.10', '0.85'])
ax.set_xlabel('Position x (nm)', labelpad=0)
ax.set_ylabel('Potential energy (eV)', labelpad=2, fontsize=8)
fig.subplots_adjust(left=.13, bottom=.24, right=.98, top=.96)
fig.savefig(TMP / 'barrier.png', dpi=255)
plt.close(fig)

fig, ax = fig_setup((5.4, 1.7))
ax.set_xlim(0, 5.7)
ax.set_ylim(0, 13)
ax.plot([0, 5.5], [1.6, 12.6], color='#12655D', linewidth=1.8)
ax.scatter([1, 5], [3.6, 11.6], color='#12655D', s=24, zorder=3)
ax.set_xticks([0,1,2,3,4,5])
ax.set_yticks([0, 4, 8, 12])
ax.grid(axis='y', color='#CFDBE4', alpha=.65, linewidth=.6)
ax.set_xlabel('Reverse bias (V)', labelpad=0)
ax.set_ylabel('1/Cⱼ² (10²² F⁻²)', fontsize=9)
fig.subplots_adjust(left=.13, bottom=.25, right=.98, top=.97)
fig.savefig(TMP / 'cv.png', dpi=255)
plt.close(fig)

def display_figure(number):
    if number not in (10, 33):
        return []
    path = TMP / ('barrier.png' if number == 10 else 'cv.png')
    plot = Image(str(path), width=325, height=101)
    plot.hAlign = 'LEFT'
    return [Spacer(1, 3), plot]

def link(anchor, title):
    return f'<link href="#{anchor}" color="#12655D">{escape(title)}</link>'

def heading(text, kind='group', anchor=None):
    return para((f'<a name="{anchor}"/>' if anchor else '') + rich(text), kind, markup=True)

def problem_block(p, solutions):
    anchor = ('a' if solutions else 'q') + str(p.number)
    target = ('q' if solutions else 'a') + str(p.number)
    header = f'<a name="{anchor}"/><font color="#12655D">{p.number:02d}</font>&nbsp;&nbsp;{rich(p.title)}'
    if p.past_exam and not solutions:
        header += f'&nbsp;&nbsp; <font color="#89501D" size="8.3">{p.past_exam} style</font>'
    jump_label = "Question ↗" if solutions else "Solution ↗"
    header += f'&nbsp;&nbsp; <font size="8.3">{link(target, jump_label)}</font>'
    blocks = [para(header, 'question', True)]
    if solutions:
        for i, step in enumerate(p.steps, 1):
            blocks.append(para(f'<font color="#12655D"><b>{i}.</b></font>&nbsp; {rich(step)}', 'step', True))
    else:
        blocks.append(para(p.prompt))
        blocks.extend(display_figure(p.number))
        blocks.append(Spacer(1, 5))
    blocks.append(Spacer(1, 9 if solutions else 10))
    return blocks

def page_decor(canvas, doc):
    canvas.setFillColor(TEAL)
    canvas.rect(0, HEIGHT-5, WIDTH, 5, fill=1, stroke=0)
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(.7)
    canvas.line(MARGIN, 40, WIDTH-MARGIN, 40)
    canvas.setFillColor(MUTED)
    canvas.setFont('Sans', 8)
    canvas.drawString(MARGIN, 25, 'ES 3063  /  Comprehensive final')
    canvas.drawRightString(WIDTH-MARGIN, 25, str(doc.page))

doc = BaseDocTemplate(str(OUT), pagesize=letter, title='ES 3063 Comprehensive Final Computational Practice',
                      author='ES 3063 study materials', pageCompression=1)
doc.addPageTemplates(PageTemplate('main', frames=[Frame(MARGIN, 55, BODY_W, HEIGHT-96,
    topPadding=0, bottomPadding=0, leftPadding=0, rightPadding=0)], onPage=page_decor))

story = [
    para('ES 3063  /  SOLID STATE DEVICES', 'kicker'),
    para('Comprehensive Final<br/>Computational Practice', 'title', True),
    para('40 original problems, from crystal geometry through ideal diode current. Work the questions first, then jump to the worked solutions to check your setup and arithmetic.', 'lede'),
]
rows = [[para('Topic', 'range'), para('Problems', 'range'), para('Worked solutions', 'range')]]
for i, g in enumerate(groups, 1):
    span = f'{g.problems[0].number:02d}–{g.problems[-1].number:02d}'
    rows.append([para(g.title, 'table'), para(link(f'groupq{i}', span), 'range', True),
                 para(link(f'groupa{i}', 'Open solutions'), 'table', True)])
table = Table(rows, colWidths=[BODY_W-204, 86, 118], hAlign='LEFT')
table.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),PALE), ('LINEBELOW',(0,0),(-1,0),.65,BORDER),
    ('LINEBELOW',(0,1),(-1,-1),.36,BORDER), ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ('LEFTPADDING',(0,0),(-1,-1),9), ('TOPPADDING',(0,0),(-1,-1),4),
    ('BOTTOMPADDING',(0,0),(-1,-1),4),
]))
story += [
    table, Spacer(1, 13),
    para('<b>Start with the six prior-exam styles.</b> ' +
         ' &nbsp;·&nbsp; '.join([link(f'q{i}', f'{i:02d}') for i in (10,12,18,19,25,36)]) +
         '. These cover the two main calculation styles from each of Exams 1–3.', 'small', True),
    Spacer(1, 8),
    para('Use q = 1.602 × 10^{−19} C, m_{0} = 9.109 × 10^{−31} kg, h = 6.626 × 10^{−34} J·s, ℏ = 1.055 × 10^{−34} J·s, hc ≈ 1240 eV·nm, and k_{B} = 8.61733 × 10^{−5} eV/K. Use 1 eV = 1.602 × 10^{−19} J.', 'small'),
    Spacer(1, 4),
    para('At 300 K use V_{T} = 0.0259 V. For Si use n_{i} = 1.50 × 10^{10} cm^{−3} and ε_{Si} = 11.7ε_{0}, with ε_{0} = 8.85 × 10^{−14} F/cm. Use any problem-specific data where given. Unless specified otherwise, assume complete ionization and nondegenerate statistics for the Si problems.', 'small'),
    PageBreak(),
    heading('Practice problems', 'title', 'questions'),
]
for solutions in (False, True):
    if solutions:
        story.extend([PageBreak(), heading('Worked solutions', 'title', 'solutions'),
                      para('Each solution shows the governing relation, substitution, and result. Linked question numbers on the opening page open the six prior-exam styles directly.', 'lede')])
    for i, g in enumerate(groups, 1):
        marker = ('groupa' if solutions else 'groupq') + str(i)
        story.append(KeepTogether([
            heading(g.chapter.upper(), 'chapter', marker), heading(g.title),
            *problem_block(g.problems[0], solutions),
        ]))
        for p in g.problems[1:]:
            story.append(KeepTogether(problem_block(p, solutions)))
story.extend([Spacer(1,6),
    heading('Course materials used', 'group'),
    para('Scope follows the comprehensive review and course equation packet. Exam-style problems use fresh values and follow the calculation formats from Exams 1–3.', 'small'),
    para(' &nbsp;·&nbsp; '.join(
        f'<link href="https://github.com/alexandrmarinez/solidstatefin/blob/main/{quote(path, safe="/")}" color="#12655D">{label}</link>'
        for label, path in [
            ('Comprehensive review', 'study/ES3063_Comprehensive_Final_Review.pdf'),
            ('Course equation packet', 'materials/reference/ES 3063 equations and formulas.pdf'),
            ('Exam 1 key', 'materials/exams/ES 3063 exam 1 solution 2026 (1).pdf'),
            ('Exam 2 key', 'materials/exams/ES 3063 Exam 2 solution (1).pdf'),
            ('Exam 3 key', 'materials/exams/exam 3 key 3063.pdf'),
        ]), 'small', True),
])
doc.build(story)
print(OUT)
