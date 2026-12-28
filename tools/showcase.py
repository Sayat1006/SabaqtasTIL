"""Басты беттегі «Бүкіл оқу жылы»: әр бөлімнен бір слайд (public/pv) және БЖБ-ның бірінші бетінің кішірейтілген жоғарғы бөлігі.
Аттары мен саны lessons.json-нан алынады, мұнда тек суреттің қай сабақтан алынатыны тұр. publish.py соңында шақырады."""
import json, os
from PIL import Image
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
PICK = {'til-5': [6, 11, 20, 26, 37, 49, 61, 74, 82, 91]}  # сабақ нөмірлері: әр бөлімнен бір ашар сұрақ (2-слайд)
def main():
    pv = json.load(open(P + '/../materials/previews.json', encoding='utf8'))
    out = {v: {str(n): pv[f'{v}:{n}:pres']['files'][1] for n in ns} for v, ns in PICK.items()}
    json.dump(out, open(P + '/samples/year.json', 'w'), separators=(',', ':'))
    im = Image.open(P + '/pv/' + pv['til-5:9:sa']['files'][0]).convert('RGB'); im = im.resize((420, round(im.height * 420 / im.width)), Image.LANCZOS); im.crop((0, 0, 420, 310)).save(P + '/assets/live/bjb.webp', quality=80)  # тек жоғарғы бөлігі, ұсақ: тапсырмасы оқылмайды
if __name__ == '__main__': main()
