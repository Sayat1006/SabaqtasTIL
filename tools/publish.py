"""Дайын материалдарды сайтқа шығару: python3 tools/publish.py
ulgi/<пән>/ файлдары мен ulgi/_src/{ad,tl}.py мазмұнынан → materials/ (жабық) және public/ (сурет, үлгі).
Керегі: LibreOffice (soffice), poppler (pdftoppm), Pillow. Бет суреттерінің атауында мазмұн хэші бар: жабық беттің мекенжайын болжап табуға болмайды."""
import glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from PIL import Image
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); M, P = R + '/materials', R + '/public'
sys.path[:0] = [R + '/ulgi/_src', R + '/tools']
import ad, tl, ad01, ad03, ad05, lessons
# курс, мазмұн модулі, қалтасы, БЖБ өтетін сабақтың нөмірі (БЖБ-сы басқа жолда шықса, None)
SETS = [('til-5', tl, '5-qazaq-tili', 9), ('adebiet-5', ad01, '5-qazaq-adebieti', None), ('adebiet-5', ad03, '5-qazaq-adebieti', None), ('adebiet-5', ad, '5-qazaq-adebieti', 5), ('adebiet-5', ad05, '5-qazaq-adebieti', None)]
SAMPLES = {'til-5': 2, 'adebiet-5': 4}  # тіркелусіз ашық үлгілер
num = lambda s: [int(x) for x in re.findall(r'\d+', s)] or [0]
plain = lambda s: re.sub(r'\{\{(.+?)\}\}', r'(\1)', re.sub(r'//(.+?)//', r'\1', s)).replace('**', '')
W = lambda p, o: (os.makedirs(os.path.dirname(p), exist_ok=True), json.dump(o, open(p, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')))

def pages(src, width, tmp):
    if not src.endswith('.pdf'):
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, src], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        src = f'{tmp}/{os.path.splitext(os.path.basename(src))[0]}.pdf'
    k = tempfile.mkdtemp(dir=tmp); subprocess.run(['pdftoppm', '-scale-to-x', str(width), '-scale-to-y', '-1', '-png', src, k + '/p'], check=True)
    return [Image.open(f).convert('RGB') for f in sorted(glob.glob(k + '/*.png'))]

def main():
    tmp = tempfile.mkdtemp(); plans, paths, prev, samples = {}, {}, {}, []
    for d in ('pv', 'samples', 'th', 'art'): shutil.rmtree(f'{P}/{d}', ignore_errors=True); os.makedirs(f'{P}/{d}')
    for f in glob.glob(R + '/ulgi/_src/art/*.png'):
        n = os.path.basename(f)[:-4]
        if not n.startswith(('km_', 'bz_')): im = Image.open(f).convert('RGB'); im.thumbnail((1600, 1600)); im.save(f'{P}/art/{n}.webp', quality=84, method=6)
    for v, m, folder, sa_n in SETS:
        n, key = m.N, f'{v}:{m.N}'; os.makedirs(f'{M}/{v}', exist_ok=True)
        src = {}
        for kind, pat, k in (('kmzh', '1_', n), ('pres', '2_', n), ('ws', '3_', n), ('sa', '4_', sa_n)):
            if k is None: continue
            f = glob.glob(f'{R}/ulgi/{folder}/{pat}*' + ('' if kind == 'sa' else f'_{k:02d}-сабақ.*'))[0]; to = f'{M}/{v}/{kind}_{k:03d}{os.path.splitext(f)[1]}'; shutil.copy(f, to); src[kind] = (to, k)
        W(f'{M}/decks/{v}-{n}.json', {'v': v, 'n': n, 'grade': int(v.split('-')[1]), 'topic': m.TOPIC, 'slides': m.SLIDES, 'quiz': [[q, o, o[k]] for q, o, k in m.QUIZ]})
        st = m.KM['stages']; plans[key] = [{'stage': s['name'], 'min': num(s['time'])[-1] - num(s['time'])[0], 'sub': s['slides'], 'teacher': [plain(t) for t in s['teacher'] if isinstance(t, str)]} for s in st]
        paths[key] = [{'s': s['name'], 'a': num(s['time'])[0], 'b': num(s['time'])[-1], 'f': num(s['slides'])[0], 'l': num(s['slides'])[-1], 'd': [plain(t) for t in s['teacher'] if isinstance(t, str)]} for s in st]
        sm = {'v': v, 'n': n, 'topic': m.TOPIC, 'bolim': re.sub(r'^\d+\.\s*', '', m.BOLIM)}; sd = f'{P}/samples/{v}'; is_sample = SAMPLES.get(v) == n; is_sample and os.makedirs(sd)
        for kind, (f, k) in src.items():
            ims = pages(f, 1280 if kind == 'pres' else 1000, tmp); names = []
            for i, im in enumerate(ims):
                h = hashlib.sha256(im.tobytes() + b'sabaqtas-til').hexdigest()[:16]; im.save(f'{P}/pv/{h}.webp', quality=80, method=6); names.append(h + '.webp')
            prev[f'{v}:{k}:{kind}'] = {'files': names, 'w': ims[0].width, 'h': ims[0].height}
            print(v, n, kind, len(ims), 'бет')
            if kind == 'sa' or not is_sample: continue  # БЖБ жауабымен бірге: оқушыға ашық тұрмауы керек
            shutil.copy(f, sd + '/' + os.path.basename(f))
            sm[kind] = {'file': os.path.basename(f), 'size': os.path.getsize(f), 'pages': [[x, im.width, im.height] for x, im in zip(names, ims)]}
        if is_sample: shutil.copy(f'{M}/decks/{v}-{n}.json', sd + '/deck.json'); samples.append(sm)
        im = Image.open(f"{R}/ulgi/_src/art/{m.SLIDES[0]['art']}.png").convert('RGB'); s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((192, 192)); im.save(f'{P}/th/{v}-{n}.webp', quality=82)
    lessons.main(); man = json.load(open(M + '/manifest.json', encoding='utf8'))
    for s in samples:
        for k in ('kmzh', 'pres', 'ws'): s[k]['name'] = next(x[k]['name'] for q, x in man.items() if q.startswith(s['v'] + ':') and k in x and x[k]['path'].endswith(s[k]['file']))
    W(M + '/plans.json', plans); W(M + '/paths.json', paths); W(M + '/previews.json', prev); W(P + '/samples/samples.json', samples)
if __name__ == '__main__': main()
