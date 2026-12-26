"""Мұғалім жүктейтін ҚТЖ (Word): python3 tools/ktzh_docx.py → materials/ktzh/<курс>.docx, index.json
Мазмұны materials/ktzh.json пен public/lessons.json-нан. «Мұғалімі: ____» жолын api/_kmzh.js толтырады."""
import json, os
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
NAMES = {'til-5': 'Қазақ тілі, 5-сынып', 'adebiet-5': 'Қазақ әдебиеті, 5-сынып'}
W = [Cm(1.2), Cm(4.2), Cm(6.2), Cm(11.0), Cm(1.7), Cm(2.4)]

def main():
    L = json.load(open(R + '/public/lessons.json', encoding='utf8')); os.makedirs(R + '/materials/ktzh', exist_ok=True); idx = {}
    for v, name in NAMES.items():
        ls = [l for l in L if l['v'] == v]; d = Document(); s = d.sections[0]
        s.orientation, s.page_width, s.page_height = WD_ORIENT.LANDSCAPE, Cm(29.7), Cm(21)
        s.left_margin = s.right_margin = Cm(1.5); s.top_margin = s.bottom_margin = Cm(1.5)
        st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(11); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman'); st.paragraph_format.space_after = Pt(0)
        for t, b in (('Күнтізбелік-тақырыптық жоспар', True), (name + f'. Барлығы {len(ls)} сабақ. 2026–2027 оқу жылы', False)):
            p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run(t); r.bold = b; r.font.size = Pt(14 if b else 12)
        d.add_paragraph('Мұғалімі: ____________________________')
        t = d.add_table(rows=1, cols=6); t.style = 'Table Grid'; t.autofit = False
        for i, w in enumerate(W): t.columns[i].width = w
        def fill(row, vals, bold=False):
            for i, (c, x) in enumerate(zip(row.cells, vals)):
                c.width = W[i]; c.text = ''; r = c.paragraphs[0].add_run(str(x)); r.bold = bold; r.font.size = Pt(10.5)
                if i in (0, 4, 5): c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            e = OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(e)
        fill(t.rows[0], ['№', 'Бөлім', 'Сабақтың тақырыбы', 'Оқу мақсаттары', 'Сағат', 'Күні'], True)
        h = OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(h); term = 0; bol = None
        for l in ls:
            if l['term'] != term:
                term = l['term']; bol = None; c = t.add_row().cells; m = c[0].merge(c[5]); r = m.paragraphs[0].add_run(f'{term}-тоқсан'); r.bold = True; m.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            fill(t.add_row(), [l['n'], l['bolim'] if l['bolim'] != bol else '', l['topic'], '\n'.join(l['goals']), 1, '.'.join(reversed(l['date'].split('-')))]); bol = l['bolim']
        d.core_properties.author = 'SABAQTAS Тіл'; d.save(f'{R}/materials/ktzh/{v}.docx'); idx[v] = f"ҚТЖ_{name.replace(', ', '_').replace(' ', '_')}.docx"; print(v, len(ls))
    json.dump(idx, open(R + '/materials/ktzh/index.json', 'w', encoding='utf8'), ensure_ascii=False)
if __name__ == '__main__': main()
