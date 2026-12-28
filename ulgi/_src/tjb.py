"""БЖБ №2–8 және ТЖБ №1–4 (екі нұсқадан). X[кілт] – bzhb.page_of пішіні. Кілт: b<нөмір>, t<нөмір>"""
import bzhb
from bzhb import L,F,tb,ev,text
X={'b1':dict(time=25,pts=[2,3,3,3,3],old=True)}  # әдебиет кілттері: ab2…ab8, at1…at4 (atjb_*.py)
def EX(nm,sec,lesson,term,time,goals,V1,V2,key,err,ttl=None,subj='Қазақ тілі'):
    '''V – [(тақырыбы, html, [дескрипторлар])]; goals – [(мақсат мәтіні, тапсырма нөмірі)]'''
    p=[len(x[2]) for x in V1]; assert p==[len(x[2]) for x in V2]==p and len(key)==len(p),nm
    return dict(nm=nm,subj=subj,sec=sec,sub='',lesson=f'{lesson}-сабақ',term=term,time=time,pts=p,goals=[f'<b>{g.split()[0]}</b> {g.split(" ",1)[1]} (№{i})' for g,i in goals],V=[V1,V2],key=[(f'№{i+1}',a,b) for i,(a,b) in enumerate(key)],err=err,**({'ttl':ttl} if ttl else {}))
import glob,os,importlib
def load():
    for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/tjb_*.py')+glob.glob(os.path.dirname(os.path.abspath(__file__))+'/atjb_*.py')): X.update(importlib.import_module(os.path.basename(f)[:-3]).X)
load()
