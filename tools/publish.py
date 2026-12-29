"""Дайын материалдарды сайтқа шығару: python3 tools/publish.py
ulgi/<пән>/ файлдары мен ulgi/_src/ (tl, dars, ad*, tjb) мазмұнынан → materials/ (жабық) және public/ (сурет, үлгі).
Керегі: LibreOffice (soffice), poppler (pdftoppm), Pillow. Бет суреттерінің атауында мазмұн хэші бар: жабық беттің мекенжайын болжап табуға болмайды.
Өзгермеген файлдың бет суреттері қайта жасалмайды; бәрін басынан жинау: FULL=1 python3 tools/publish.py"""
import filecmp, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from PIL import Image
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); M, P = R + '/materials', R + '/public'
sys.path[:0] = [R + '/ulgi/_src', R + '/tools']
import ad, tl, ad01, ad03, ad05, dars, tjb, lessons, showcase
from concurrent.futures import ProcessPoolExecutor
# курс, мазмұн модулі, қалтасы, сол сабақта өтетін жиынтық жұмыстың файлы (жоқ болса, None)
TL, AD = '5-qazaq-tili', '5-qazaq-adebieti'
SA, SAD = [{**f, **{int(x['lesson'].split('-')[0]): f"4_{x['nm'].replace(' ', '_')}.pdf" for q, x in tjb.X.items() if 'nm' in x and (q[0] == 'a') == a}} for a, f in ((False, {9: '4_БЖБ_№1.pdf'}), (True, {5: '4_БЖБ_№1.pdf'}))]
SETS = [('til-5', m, TL, SA.get(m.N)) for m in sorted([tl] + dars.ALL(), key=lambda m: m.N)] + [('adebiet-5', m, AD, SAD.get(m.N)) for m in sorted([ad01, ad03, ad, ad05] + dars.ALL('ade'), key=lambda m: m.N)]
SAMPLES = {'til-5': 2, 'adebiet-5': 4}  # тіркелусіз ашық үлгілер
num = lambda s: [int(x) for x in re.findall(r'\d+', s)] or [0]
plain = lambda s: re.sub(r'\{\{(.+?)\}\}', r'(\1)', re.sub(r'//(.+?)//', r'\1', s)).replace('**', '')
W = lambda p, o: (os.makedirs(os.path.dirname(p), exist_ok=True), json.dump(o, open(p, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')))

FULL = os.environ.get('FULL') == '1'

def convert(a):  # Word/PowerPoint → PDF, бір LibreOffice үдерісі көп файлды өңдейді
    i, fs, tmp = a
    subprocess.run(['soffice', f'-env:UserInstallation=file://{tmp}/lo{i}', '--headless', '--convert-to', 'pdf', '--outdir', f'{tmp}/{i}', *fs], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return {f: f'{tmp}/{i}/{os.path.splitext(os.path.basename(f))[0]}.pdf' for f in fs}

def pages(a):
    pdf, width, tmp = a
    k = tempfile.mkdtemp(dir=tmp); subprocess.run(['pdftoppm', '-scale-to-x', str(width), '-scale-to-y', '-1', '-png', pdf, k + '/p'], check=True); out = []
    for f in sorted(glob.glob(k + '/*.png')):
        im = Image.open(f).convert('RGB'); h = hashlib.sha256(im.tobytes() + b'sabaqtas-til').hexdigest()[:16]; im.save(f'{P}/pv/{h}.webp', quality=76, method=5); out.append([h + '.webp', im.width, im.height])
    shutil.rmtree(k); return out

def art(f):
    n = os.path.basename(f)[:-4]; o = f'{P}/art/{n}.webp'
    if not FULL and os.path.exists(o) and os.path.getmtime(o) >= os.path.getmtime(f): return
    if not n.startswith(('km_', 'bz_')) or n in ('bz_new', 'bz_listen'): im = Image.open(f).convert('RGB'); im.thumbnail((1600, 1600)); im.save(f'{P}/art/{n}.webp', quality=84, method=6)

def main():
    need = {x for _, m, *_ in SETS for s in m.SLIDES for x in [s.get('art')] + [i.get('art') for i in s.get('items', []) if isinstance(i, dict)] if x}
    no = sorted(x for x in need if not os.path.exists(f'{R}/ulgi/_src/art/{x}.png')); assert not no, f'сурет жоқ: {no}'
    tmp = tempfile.mkdtemp(); plans, paths, prev, samples = {}, {}, {}, []
    old = {} if FULL or not os.path.exists(M + '/previews.json') else json.load(open(M + '/previews.json', encoding='utf8')); PG = {}
    for d in ('samples', 'th') + (('pv', 'art') if FULL else ()): shutil.rmtree(f'{P}/{d}', ignore_errors=True); os.makedirs(f'{P}/{d}')
    for d in ('pv', 'art'): os.makedirs(f'{P}/{d}', exist_ok=True)
    SRC = {}
    for v, m, folder, sa in SETS:  # ТЖБ сабағында жұмыс парағы болмайды
        os.makedirs(f'{M}/{v}', exist_ok=True); src = SRC[v, m.N] = {}
        for kind, name in (('kmzh', f'1_ҚМЖ_{m.N:02d}-сабақ.docx'), ('pres', f'2_Слайд_{m.N:02d}-сабақ.pptx'), ('ws', None if hasattr(m, 'NOWS') else f'3_Жұмыс_парағы_{m.N:02d}-сабақ.pdf'), ('sa', sa)):
            if not name: continue
            f = f'{R}/ulgi/{folder}/{name}'; o = src[kind] = f'{M}/{v}/{kind}_{m.N:03d}{os.path.splitext(f)[1]}'; q = old.get(f'{v}:{m.N}:{kind}')
            if q and os.path.exists(o) and filecmp.cmp(f, o, shallow=False) and all(os.path.exists(f'{P}/pv/{x}') for x in q['files']): PG[o] = [[x, q['w'], q['h']] for x in q['files']]; continue
            shutil.copy(f, o)
    every = [f for s in SRC.values() for f in s.values() if f not in PG]; office = [f for f in every if not f.endswith('.pdf')]; pdf = {f: f for f in every}
    for f in office: os.makedirs(tmp, exist_ok=True)
    # kmzh_002 атауы екі пәнде де бар, сондықтан топтар пән бойынша бөлінеді
    groups = [(f'{v}{i}', g, tmp) for v in ('til-5', 'adebiet-5') for i in range(3) for g in [[f for f in office if f'/{v}/' in f][i::3]] if g]
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(art, glob.glob(R + '/ulgi/_src/art/*.png')))
        for d in ex.map(convert, groups): pdf.update(d)
        print('PDF дайын:', len(office)); PG.update(zip(every, ex.map(pages, [(pdf[f], 1200 if '/pres_' in f else 1000, tmp) for f in every], chunksize=4)))
    for v, m, folder, sa in SETS:
        n, key, src = m.N, f'{v}:{m.N}', SRC[v, m.N]
        W(f'{M}/decks/{v}-{n}.json', {'v': v, 'n': n, 'grade': int(v.split('-')[1]), 'topic': m.TOPIC, 'slides': m.SLIDES, 'quiz': [[q, o, o[k]] for q, o, k in m.QUIZ]})
        st = m.KM['stages']; plans[key] = [{'stage': s['name'], 'min': num(s['time'])[-1] - num(s['time'])[0], 'sub': s['slides'], 'teacher': [plain(t) for t in s['teacher'] if isinstance(t, str)]} for s in st]
        paths[key] = [{'s': s['name'], 'a': num(s['time'])[0], 'b': num(s['time'])[-1], 'f': num(s['slides'])[0], 'l': num(s['slides'])[-1], 'd': [plain(t) for t in s['teacher'] if isinstance(t, str)]} for s in st]
        sm = {'v': v, 'n': n, 'topic': m.TOPIC, 'bolim': re.sub(r'^\d+\.\s*', '', m.BOLIM)}; sd = f'{P}/samples/{v}'; is_sample = SAMPLES.get(v) == n; is_sample and os.makedirs(sd)
        for kind, f in src.items():
            pg = PG[f]; prev[f'{v}:{n}:{kind}'] = {'files': [x[0] for x in pg], 'w': pg[0][1], 'h': pg[0][2]}
            if kind == 'sa' or not is_sample: continue  # БЖБ жауабымен бірге: оқушыға ашық тұрмауы керек
            shutil.copy(f, sd + '/' + os.path.basename(f))
            sm[kind] = {'file': os.path.basename(f), 'size': os.path.getsize(f), 'pages': pg}
        if is_sample: shutil.copy(f'{M}/decks/{v}-{n}.json', sd + '/deck.json'); samples.append(sm)
        im = Image.open(f"{R}/ulgi/_src/art/{m.SLIDES[0]['art']}.png").convert('RGB'); s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((192, 192)); im.save(f'{P}/th/{v}-{n}.webp', quality=82)
    keep = {x[0] for g in PG.values() for x in g}  # ескі бет суреттері мен өшірілген сахналар қалып қоймасын
    for f in glob.glob(P + '/pv/*.webp'): os.path.basename(f) in keep or os.remove(f)
    for f in glob.glob(P + '/art/*.webp'): os.path.exists(f'{R}/ulgi/_src/art/{os.path.basename(f)[:-5]}.png') or os.remove(f)
    lessons.main(); man = json.load(open(M + '/manifest.json', encoding='utf8'))
    for s in samples:
        for k in ('kmzh', 'pres', 'ws'): s[k]['name'] = next(x[k]['name'] for q, x in man.items() if q.startswith(s['v'] + ':') and k in x and x[k]['path'].endswith(s[k]['file']))
    print(len(SETS), 'сабақ,', sum(len(x) for x in PG.values()), 'бет'); shutil.rmtree(tmp); W(M + '/plans.json', plans); W(M + '/paths.json', paths); W(M + '/previews.json', prev); W(P + '/samples/samples.json', samples); showcase.main()
if __name__ == '__main__': main()
