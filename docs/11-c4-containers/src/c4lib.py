"""Мини-библиотека для диаграмм C4 (Graphviz). Цвета по умолчанию как в C4-модели."""
import subprocess

FONT = 'Liberation Sans'
COL = {'person': ('#08427B', 'white'), 'system': ('#1168BD', 'white'),
       'external': ('#8C8C8C', 'white'), 'container': ('#438DD5', 'white'), 'component': ('#85BBF0', '#000000'),
       'db': ('#438DD5', 'white')}

def node(id, kind, name, tech, desc, width=2.6):
    fill, fc = COL[kind]
    shape = 'cylinder' if kind == 'db' else 'box'
    style = 'filled' if kind == 'db' else 'rounded,filled'
    tag = {'person': 'Person', 'system': 'Программная система', 'external': 'Внешняя система',
           'container': 'Контейнер', 'db': 'Контейнер', 'component': 'Компонент'}[kind]
    tline = f'[{tag}' + (f': {tech}' if tech else '') + ']'
    desc_html = '<br/>'.join(desc.split('\n'))
    lab = (f'<<table border="0" cellborder="0" cellspacing="1"><tr><td><font point-size="14" color="{fc}"><b>{name.replace(chr(10), '<br/>')}</b></font></td></tr>'
           f'<tr><td><font point-size="10" color="{fc}">{tline}</font></td></tr>'
           + (f'<tr><td><font point-size="11" color="{fc}">{desc_html}</font></td></tr>' if desc.strip() else '') + '</table>>')
    return (f'  {id} [shape={shape}, style="{style}", fillcolor="{fill}", color="{fill}", label={lab}, margin="0.2,0.12"];')

def edge(a, b, label, both=False, style=''):
    lab = label.replace('\n', '<br/>')
    d = ', dir=both' if both else ''
    s = f', style={style}' if style else ''
    return f'  {a} -> {b} [label=<{lab}>{d}{s}];'

def render(name, body, rankdir='TB', extra=''):
    g = ['digraph G {',
         f'  rankdir={rankdir}; nodesep=0.7; ranksep=1.15; pad=0.3; dpi=120; splines=true; compound=true; newrank=true;',
         f'  node [fontname="{FONT}"]; edge [fontname="{FONT}", fontsize=10, color="#444444", arrowsize=0.9, penwidth=1.2];',
         extra] + body + ['}']
    open(name + '.dot', 'w', encoding='utf-8').write('\n'.join(g))
    subprocess.run(['dot', '-Tpng', name + '.dot', '-o', name + '.png'], check=True)
    subprocess.run(['dot', '-Tsvg', name + '.dot', '-o', name + '.svg'], check=True)
