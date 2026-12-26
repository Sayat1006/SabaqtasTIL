"""ҚТЖ (Word) → materials/ktzh.json: сабақ нөмірі, бөлімі, тақырыбы, оқу мақсаттары.
Іске қосу: python3 tools/ktzh.py <нұсқа, мыс. til-5> <қтж.docx>
Мәтін ҚТЖ-дан сөзбе-сөз алынады (тек артық бос орын жойылады); түзетулер FIX ішінде ашық жазылады."""
import json, os, re, sys
import docx
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'materials', 'ktzh.json')
cl = lambda s: re.sub(r'\s+', ' ', s or '').strip()
# ҚТЖ-дағы анық қате терілген сөздер (тексеру тізімінде де бар)
FIX = {'Адамзт': 'Адамзат', 'қарым қатынас': 'қарым-қатынас', 'Тіл-қарым': 'Тіл – қарым', 'Адамгерші лік - асыл': 'Адамгершілік – асыл', 'қолданыл-ған': 'қолданылған',
  'қайда?"': 'қайда?»', 'Сәбитұлы. Асанқайғының': 'Сәбитұлы. «Асанқайғының', 'сыны . Туған': 'сыны. Туған', 'табылады» .': 'табылады».', 'жерің-ұйығың': 'жерің – ұйығың',
  'Сән.Талғам': 'Сән. Талғам', 'Сейітқұл-заманынан': 'Сейітқұл – заманынан', 'Мен - адамдық': 'Мен – адамдық', '–асыл': '– асыл', '–ақылдың': '– ақылдың', 'сабақ.БЖБ': 'сабақ. БЖБ'}

def goals(s):
    s = re.sub(r'(\d)\.\s*(\d)\.\s*(\d)\.\s*(\d+)', r'\1.\2.\3.\4', cl(s))
    return [cl(x).rstrip(';') for x in re.split(r'(?=\b\d\.\d\.\d\.\d+)', s) if re.match(r'\d\.\d', x)]

tidy = lambda b: re.sub(r'^\d+\.\s*', '', b).rstrip('. ')

def run(v, path):
    t = max(docx.Document(path).tables, key=lambda t: len(t.rows))
    out, term, bol, skipped = [], 1, '', []
    for r in t.rows[1:]:
        c, p = [], None
        for x in r.cells:
            if x._tc is not p: p = x._tc; c.append(cl(x.text))
        line = ' '.join(c)
        m = re.search(r'([1-4]|[IІ]{1,3}|[IІ]V)\s*-?\s*тоқсан', line)
        if m and not goals(line): term = {'I': 1, 'II': 2, 'III': 3, 'IV': 4}.get(m[1].replace('І', 'I')) or int(m[1]); continue
        z = re.search(r'ТЖБ\s*№\s*(\d)', line)
        if z and not goals(line): out.append({'n': len(out) + 1, 'term': term, 'bolim': tidy(bol), 'topic': f'ТЖБ №{z[1]}', 'goals': []}); continue
        i = next((k for k, x in enumerate(c) if goals(x)), None)
        if i is None or i < 1: skipped.append(line); continue
        topic, b = c[i - 1], (c[i - 2] if i > 1 else '')
        if b and not re.fullmatch(r'[\d\-–, ]+', b): bol = b
        for a, z in FIX.items(): topic, bol = topic.replace(a, z), bol.replace(a, z)
        topic = re.sub(r'[.\s]*БЖБ\s*№?\s*(\d+)', r'. БЖБ №\1', topic)
        h = next((int(x) for x in c[i + 1:] if re.fullmatch(r'\d+', x)), 1)
        for _ in range(h): out.append({'n': len(out) + 1, 'term': term, 'bolim': tidy(bol), 'topic': topic.rstrip('. '), 'goals': goals(c[i])})
    all_ = json.load(open(OUT, encoding='utf8')) if os.path.exists(OUT) else {}
    all_[v] = out
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(all_, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print(v, len(out), 'сабақ; тоқсан бойынша', [sum(x['term'] == k for x in out) for k in (1, 2, 3, 4)])
    print('алынбаған жолдар:', [x for x in skipped if x])
if __name__ == '__main__': run(*sys.argv[1:3])
