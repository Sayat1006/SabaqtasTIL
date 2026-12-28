"""materials/ktzh.json + materials/<нұсқа>/ файлдары → public/lessons.json, materials/manifest.json.
Күндері: 2026–2027 оқу жылының апталары (төмендегі WEEKS); мұғалім өз күндерін кабинетте белгілейді."""
import datetime as D, glob, json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); M = os.path.join(ROOT, 'materials')
# әр тоқсанның бірінші дүйсенбісі мен апта саны
WEEKS = {1: ('2026-08-31', 8), 2: ('2026-11-02', 8), 3: ('2027-01-04', 11), 4: ('2027-03-29', 8)}
DAYS = {'til': [0, 2, 4], 'adebiet': [1, 3]}  # әдепкі күндер: дс-ср-жм, сс-бс
NAME = {'til': 'Қазақ_тілі', 'adebiet': 'Қазақ_әдебиеті'}
KN = {'kmzh': 'ҚМЖ', 'pres': 'Слайд', 'ws': 'Жұмыс_парағы', 'sa': 'БЖБ'}
def sub_of(v, n, topic):
    """Сабақтың айырмасы (тыңдалым, зат есім…): слайд мұқабасынан. Аттас сабақтар тізімде осымен ажыратылады."""
    p = f'{M}/decks/{v}-{n}.json'
    if not os.path.exists(p): return ''
    c = json.load(open(p, encoding='utf8'))['slides'][0]; t, s = c.get('title', ''), c.get('sub', '')
    m = re.match(r'\d+-сабақ: (.+)', s)
    s = m[1] if m else t if t[:1].islower() else '' if re.match(r'\d+-сабақ', s) else s
    s = re.sub(r'\.? ?(БЖБ|ТЖБ) №\d+$', '', s)
    return '' if s.strip('«» ') in topic else s[:1].upper() + s[1:]
def topic_of(v, l):
    """Тақырыбы: сабақтың өзінен (автордың аты оқулықтағыдай, тыныс белгісі түзетілген); жиынтық жұмыстың нөмірі сәйкес келмесе, ҚТЖ-дағысы қалады."""
    p = f"{M}/decks/{v}-{l['n']}.json"; ex = lambda t: re.findall(r'(?:БЖБ|ТЖБ) ?№ ?\d+', t)
    t = json.load(open(p, encoding='utf8'))['topic'] if v.startswith('adebiet') and os.path.exists(p) else l['topic']
    return t if ex(t) == ex(l['topic']) else l['topic']
def main():
    kt = json.load(open(f'{M}/ktzh.json', encoding='utf8')); out = []; man = {}
    for v, ls in kt.items():
        subj, grade = v.split('-')
        for term, (mon, wk) in WEEKS.items():
            rows = [l for l in ls if l['term'] == term]; per = len(DAYS[subj]); m0 = D.date.fromisoformat(mon)
            for i, l in enumerate(rows):
                l = {**l, 'topic': topic_of(v, l)}
                # сабақ апталарға бірқалыпты бөлінеді; аптасына сағаттан асса, соңғы күнге түседі
                w = min(i // per, wk - 1); k = min(i - w * per, per - 1)
                date = (m0 + D.timedelta(days=7 * w + DAYS[subj][k])).isoformat()
                key = f"{v}:{l['n']}"; files = {}
                for kind in KN:
                    f = glob.glob(f"{M}/{v}/{kind}_{l['n']:03d}.*")
                    if f: files[kind] = {'path': f"{v}/{os.path.basename(f[0])}", 'name': f"{'ТЖБ' if kind == 'sa' and 'ТЖБ' in l['topic'] else KN[kind]}_{NAME[subj]}_{grade}-сынып_{l['n']:02d}_{re.sub(r'[^\w–-]+', '_', l['topic'])[:60].strip('_')}{os.path.splitext(f[0])[1]}"}
                if files: man[key] = {'date': date, **files}
                sa = bool(re.search('БЖБ|ТЖБ', l['topic']))
                out.append({'v': v, 'grade': int(grade), 'n': l['n'], 'disp': str(l['n']), 'term': term, 'topic': l['topic'], 'sub': sub_of(v, l['n'], l['topic']), 'bolim': l['bolim'], 'goals': l['goals'], 'date': date,
                            **{k: k in files for k in KN}, 'exam': sa})
    json.dump(out, open(f'{ROOT}/public/lessons.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(man, open(f'{M}/manifest.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(out), 'сабақ,', len(man), 'дайын')
if __name__ == '__main__': main()
