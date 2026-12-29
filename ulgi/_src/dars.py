"""Қазақ тілі сабақтарының ықшам сипаттамасы → слайд, ҚМЖ, жұмыс парағы, тексеру тізімі.
Мазмұны til_s1.py … til_s8.py файлдарында. Оқу мақсаттары materials/ktzh.json-нан (ҚТЖ) өзгеріссіз алынады."""
import json, os, re, html
R=os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
KT={x['n']:x for x in json.load(open(R+'/materials/ktzh.json',encoding='utf8'))['til-5']}
SUBJ='Қазақ тілі'; COLOR=('#0E7C86','#E3F4F5'); OQ='Дәулетбекова Ж., Қосымова Г. Қазақ тілі, 5-сынып. Алматы: Атамұра, 2017'
OWN='Мәтінді SABAQTAS Тіл осы сабақ үшін құрастырды'
# пән баптаулары: til – Қазақ тілі, ad – Қазақ әдебиеті. ex – БЖБ/ТЖБ кілтінің алды (tjb.X: b2, t1 / ab2, at1)
_K=json.load(open(R+'/materials/ktzh.json',encoding='utf8'))
CR={'til':dict(KT=KT,SUBJ=SUBJ,COLOR=COLOR,OQ=OQ,pre='til',ex='',k='Тілдік бағдар'),
    'ad':dict(KT={x['n']:x for x in _K['adebiet-5']},SUBJ='Қазақ әдебиеті',COLOR=('#8E3BB8','#F3E8FA'),OQ='Керімбекова Б., Қуанышбаева Ә. Қазақ әдебиеті, 5-сынып. Алматы: Мектеп, 2017',pre='ade',ex='a',k='Әдебиет теориясы')}
for _c in CR.values(): _c['B0']=list(dict.fromkeys(x['bolim'] for x in _c['KT'].values()))
# ҚТЖ-дағы есімдер мен атаулар оқулықтағы жазылуына келтіріледі, мақсаттардың тек пішімі түзетіледі
def norm(t): return t.replace('Қабанбаев','Қабанбай').replace('Нұрмағанбетов','Нұрмағамбетов').replace('«Менің атым Қожа»','«Менің атым – Қожа»').replace('етсең табылады»','етсең табылады?»').replace('Қожа» Өзім','Қожа». Өзім').replace('бала» Алданған','бала». Алданған')
# сөйлем ортасында да бас әріппен жазылатын сөздер (жалқы есім, қысқарған сөз)
PROPER=re.compile(r'(Абай|Антон|Асан|Атымтай|Ахмет|Ая|Ақтан|Бауыржан|Бердібек|Джек|Дулат|Кендебай|Көбікті|Қарлыға|Манап|Мұхтар|Ривера|Сейітқұл|Сержан|Тайбурыл|Ыбырай|Қазақстан|Қали|Қожа|Құртқа|Қобыланды|ТЖБ|БЖБ|ҚМЖ|QR)')
low=lambda t: t if PROPER.match(t) else t[0].lower()+t[1:]
def goal(g):
    m_=re.match(r'\s*([\d.]*\d)[\s.–-]*(.+?)[\s.]*$',g); t=m_[2].replace('талдапп','талдап').replace('іс- әрекеті','іс-әрекеті'); return m_[1]+' '+t[0].lower()+t[1:]
e=html.escape; LET='ABCD'
# ── блоктар ──
def I(title,items,art=None,k=None,note='',text=None): return dict(b='I',title=title,items=items,art=art,k=k,note=note,text=text)
def O(p,title,steps,ans='',art=None,note='',k='Мәтінмен жұмыс'): return dict(b='O',p=p,title=title,items=steps,ans=ans,art=art,note=note,k=f'{k} · {p}-бет')   # оқулықпен жұмыс
def Y(title,text,qa,art=None): return dict(b='Y',title=title,text=text,qa=qa,art=art)   # мұғалім дауыстап оқитын өз мәтініміз
def T(title,head,rows,hide=(1,),lv='',w=None,note='',q='',src=''): return dict(b='T',title=title,head=head,rows=[list(r) for r in rows],hide=list(hide),lv=lv,w=w or [round(1/len(head),3)]*len(head),note=note,q=q)
def J(lv,q,ans,art=None,ln=3,note='',starts=()): return dict(b='J',lv=lv,q=q,ans=ans,art=art,ln=ln,note=note,starts=list(starts))   # starts – сөйлемнің басы (тірек)
# ── белсенді жұмыс: слайдта, тақтада, ҚМЖ-да, парақта бірдей ──
def SORT(title,cols,chips,lv='A',note=''): return dict(b='S',title=title,cols=cols,chips=[list(x) for x in chips],lv=lv,note=note)   # chips: (сөз, баған нөмірі)
def ORD(title,items,art,lv='A',note=''): return dict(b='R',title=title,items=[list(x) for x in items],art=art,lv=lv,note=note)   # items: (мәтін, дұрыс орны), экрандағы ретімен
def WHO(clues,ans,art,note='',title='Бұл кім?'): return dict(b='W',title=title,clues=clues,ans=ans,art=art,note=note)
def TEAM(title,mins,items,out,ans,lv='',pair=False,note='',col='Жауабы'): return dict(col=col,b='G',title=title,mins=mins,items=items,out=out,ans=ans,lv=lv,pair=pair,note=note)   # items: (топ не рөл, [тапсырма])
def Q(text,by,art=None,title='Мәнерлеп оқимыз',note='',qa=()): return dict(b='Q',text=text,by=by,art=art,title=title,note=note,qa=list(qa))   # шағын үзінді: дереккөзі by ішінде
def M(wrong,right,why): return dict(b='M',wrong=wrong,right=right,why=why)
def K3(title,items,note=''): return dict(b='3',title=title,items=items,note=note)   # үш сурет: (art, аты, мәтіні)
class L: pass
LV={'A':'түсіну','B':'қолдану','C':'талдау'}; LVN={'A':'Түсінемін','B':'Қолданамын','C':'Талдаймын'}
def D(n,p,sub,art,ask,aims,B1,B2,quiz,home,value,refl=None,bye=None,q=(),e_=(),a=(),n_=(),st=('Негізгі бөлім','Практика'),arts=(),bz=None,by=None,c='til',ttl=None):
    ttl0=ttl; cr=CR[c]; k=cr['KT'][n]; m=L(); m.__name__=f"{cr['pre']}{n:03d}"; m.N=n; m.CR=c; m.SUBJ=cr['SUBJ']; m.COLOR=cr['COLOR']; m.OQ=cr['OQ']; m.BOLIM=f"{cr['B0'].index(k['bolim'])+1}. {k['bolim']}"; m.TOPIC=norm(re.sub(r'\s*БЖБ №\d+\.?','',k['topic']).strip()).rstrip('.') if c=='ad' else re.sub(r'\s*БЖБ №\d+\.?','',k['topic']).strip(); m.QUIZ=quiz; m.bz=bz
    if m.TOPIC.startswith('Нәтиже'): m.TOPIC=f"Нәтиже сабақ: {sub}"; ttl=sub; sub2=f'{n}-сабақ. Нәтиже сабақ'
    else: ttl=m.TOPIC; sub2=f'{n}-сабақ: {sub}'
    tz=str(bz or '').startswith('t'); BN=('ТЖБ' if tz else 'БЖБ')+f" №{str(bz).lstrip('t')}"
    if tz: m.TOPIC=ttl=BN; sub2=f'{n}-сабақ: {sub}'
    elif bz: m.TOPIC=m.TOPIC.rstrip('. ')+f'. {BN}'; sub2+=f'. {BN}'
    if ttl0: ttl=ttl0
    pool=[art,*arts] or [art]; it=iter(range(10**6)); nxt=lambda x=None: x or pool[next(it)%len(pool)]
    G=[re.sub(r'<.*?>','',g).rsplit(' (№',1)[0] for g in __import__('tjb').X[cr['ex']+bz]['goals']] if tz else [goal(g) for g in k['goals']] if c=='ad' else k['goals']; S=[]; W=[]; key=[]; rub=[]; fl=[False]
    S+=[{'t':'cover','kicker':'5-сынып · '+cr['SUBJ'],'title':ttl,'sub':sub2,'art':art,'notes':f'Ұйымдастыру. Оқулық: {p}-бет.'},
        {'t':'ask','q':ask[0],'art':ask[2] if len(ask)>2 else pool[-1],'notes':ask[1]},
        {'t':'aims','title':'Бүгін үйренеміз','items':[x[0].upper()+x[1:] for x in aims],'notes':'Оқу мақсаттары (ҚТЖ): '+'; '.join(G)+'.'}]
    def sec(bl):
        te=[]; f=len(S)+1; stu=[]; asz=[]; ws0=len(W)+1; pg=[]
        for b in bl:
            c=len(S)+1; t=b['b']
            if t in 'IO':
                fl[0]=not fl[0]
                s={'t':'idea','kicker':b['k'] or cr['k'],'title':b['title'],'art':nxt(b['art']),'list':b['items'],'notes':' '.join(x for x in((b['note']),('Күтілетін жауап: '+b['ans']) if b.get('ans') else '',('Мәтін оқулықтың %s-бетінен оқылады, слайдқа толық қойылмаған.'%b['p']) if t=='O' else '') if x)}
                if fl[0]: s['flip']=True
                if b.get('text'): s['text']=b['text']
                S.append(s)
                if t=='I': te+=[f"**{b['title']} (сл. {c}).** "+(b['text']+' ' if b.get('text') else '')+'; '.join(x.rstrip('.') for x in b['items'])+'.'+(' '+b['note'] if b['note'] else '')]
                else:
                    pg.append(b['p']); te+=[f"**{b['title']} (сл. {c}).** Оқулық, {b['p']}-бет.",{'num':b['items']}]+(['{{'+b['ans']+'}}'] if b['ans'] else [])+([b['note']] if b['note'] else []); stu.append('Оқулықтағы мәтінмен жұмыс істейді.')
            elif t=='Y':
                S.append({'t':'idea','kicker':'Тыңдалым','title':b['title'],'art':nxt(b['art']),'list':[x for x,_ in b['qa']],'notes':'Мұғалім мәтінді екі рет дауыстап оқиды: '+b['text']+' ('+OWN+'.) Жауаптары: '+' '.join(f'{i+1}) {y}' for i,(_,y) in enumerate(b['qa']))})
                te+=[f"**Тыңдалым: {b['title']} (сл. {c}).** Мұғалім мәтінді екі рет дауыстап оқиды:",'//'+b['text']+'//',{'small':OWN+'.'},{'num':[x+' {{'+y+'}}' for x,y in b['qa']]}]; stu.append('Тыңдайды, сұраққа жауап береді.'); asz.append('Тыңдалым – **2 балл**'); rub.append(['Тыңдалым сұрақтарына дәл жауап береді',2])
                W.append((b['title'],'Тыңдалым',lambda h,b=b: ''.join(f'<p class="q">{i+1}. {e(x)}</p>'+h.ln(1) for i,(x,_) in enumerate(b['qa'])),'')); key.append((None,'; '.join(f'{i+1}) {y}' for i,(_,y) in enumerate(b['qa']))))
            elif t=='T':
                l=b['lv']; tt=(l+'. ' if l else '')+b['title']
                S.append({'t':'table','title':tt,'head':b['head'],'w':b['w'],'hide':b['hide'],'rows':b['rows'],'notes':' '.join(x for x in(b['q'],b['note'],'Жауабын оқушылар айтқан соң ашыңыз.') if x)})
                ww=[int(5030*x/sum(b['w'])) for x in b['w']]
                te+=[f"**{tt} (сл. {c}).** {b['q'] or 'Жауабы талқылаудан кейін ашылады.'} //[{LV.get(l,'талдау')}]//"+(' '+b['note'] if b['note'] else ''),{'table':{'head':b['head'],'w':ww,'rows':[['{{'+x+'}}' if j in b['hide'] else x for j,x in enumerate(r)] for r in b['rows']]}}]
                asz.append(f"{l or 'Кесте'} – **2 балл**"); rub.append([(f"{l}: {low(b['title'])}" if l else b['title']).rstrip('?')+('?' if b['title'][-1]=='?' else ''),2]); stu.append(f"{l+'-ны' if l else 'Кестені'} {'жұппен' if l in('','A') else 'жеке'} орындайды.")
                W.append(((l+' деңгейі: ' if l else '')+(b['title'] if not l else low(b['title'])),LVN.get(l,'Талдау'),lambda h,b=b: (f'<p class="q">{e(b["q"])}</p>' if b['q'] else '')+h.tb(b['head'],[['' if j in b['hide'] else e(x) for j,x in enumerate(r)] for r in b['rows']],[100*x/sum(b['w']) for x in b['w']],9 if max(len(x) for r in b['rows'] for j,x in enumerate(r) if j in b['hide'])<45 else 13),l))
                key.append((l,'; '.join(f"{r[0] if 0 not in b['hide'] else i+1}: {', '.join(r[j] for j in b['hide'])}" for i,r in enumerate(b['rows']))))
            elif t=='J':
                l=b['lv']; s={'t':'job','level':l,'q':b['q'],'answer':b['ans']}; 
                if b['art'] or l=='C': s['art']=nxt(b['art'])
                if b['note']: s['notes']=b['note']
                if b['starts']: s['starts']=b['starts']
                S.append(s); q1=b['q'].replace('\n',' ')
                te+=[f"**{l} (сл. {c}).** {q1} //[{LV[l]}]//",'{{'+b['ans']+'}}']+([f"Тірек: {'; '.join(b['starts'])}"] if b['starts'] else [])+([b['note']] if b['note'] else [])
                asz.append(f"{l} – **{'+1 (бонус)' if l=='C' else '2 балл'}**"); rub.append([f"{l} тапсырмасы"+(' (бонус)' if l=='C' else ''),'+1' if l=='C' else 2]); stu.append('C-ны қалаған оқушы орындайды.' if l=='C' else f'{l} тапсырмасын орындайды.')
                W.append((f'{l} деңгейі',LVN[l],lambda h,b=b: '<p class="q">'+e(b['q']).replace('\n','<br>')+'</p>'+h.ln(b['ln']),l)); key.append((l,b['ans']))
            elif t=='S':
                l=b['lv']; S.append({'t':'sort','title':f"{l}. {b['title']}",'cols':b['cols'],'chips':b['chips'],'notes':(b['note']+' ' if b['note'] else '')+'Әр басқанда бір сөз өз бағанына түседі. Алдымен оқушылар айтады.'})
                an='; '.join(f"{x} – {', '.join(low(y) for y,j in b['chips'] if j==i)}" for i,x in enumerate(b['cols']))
                te+=[f"**{l}. {b['title']} (сл. {c}).** Оқушылар әр мысалды тиісті бағанға бөледі. //[{LV[l]}]//",'{{'+an+'}}']; asz.append(f'{l} – **2 балл**'); rub.append([f"{l}: {low(b['title'])}",2]); stu.append('Мысалдарды топтастырады, таңдауын түсіндіреді.')
                W.append((l+' деңгейі: '+low(b['title']),LVN[l],lambda h,b=b: '<p class="q">Тиісті бағанға жаз: '+e('; '.join(low(x) for x,_ in b['chips']))+'.</p>'+h.tb(b['cols'],[['']*len(b['cols'])],None,24),l)); key.append((l,an))
            elif t=='R':
                l=b['lv']; S.append({'t':'order','level':l,'title':b['title'],'items':b['items'],'art':nxt(b['art']),'notes':(b['note']+' ' if b['note'] else '')+'Әр басқанда келесі оқиғаның нөмірі шығады.'})
                an=' → '.join(x for x,_ in sorted(b['items'],key=lambda z:z[1])); te+=[f"**{l}. {b['title']} (сл. {c}).** Жұппен реттейді. //[{LV[l]}]//",'{{'+an+'}}']; asz.append(f'{l} – **2 балл**'); rub.append([f"{l}: {low(b['title'])}",2]); stu.append('Оқиғаларды жұппен реттейді.')
                W.append((l+' деңгейі: '+low(b['title']),LVN[l],lambda h,b=b: '<p class="q">Ұяшыққа 1–%d санын жаз.</p>'%len(b['items'])+''.join(f'<p class="ev"><span class="box"><i></i></span>{e(x)}</p>' for x,_ in b['items']),l)); key.append((l,'жоғарыдан төмен: '+', '.join(str(j) for _,j in b['items'])))
            elif t=='W':
                S.append({'t':'who','title':b['title'],'clues':b['clues'],'answer':b['ans'],'art':b['art'],'notes':(b['note']+' ' if b['note'] else '')+'Белгілер бір-бірлеп ашылады. Неғұрлым ерте тапса, соғұрлым жақсы.'})
                te+=[f"**Ойын «{b['title']}» (сл. {c}).** Белгілер бір-бірлеп ашылады:",{'num':b['clues']},'{{'+b['ans']+'}}']; stu.append('Белгісі бойынша кейіпкерді табады.')
            elif t=='G':
                l=b['lv']; tt=(l+'. ' if l else '')+b['title']; nm='Жұптық жұмыс' if b['pair'] else 'Топтық жұмыс'
                S.append({'t':'team','kicker':f"{nm} · {b['mins']} минут",'title':tt,'items':[{'name':x,'list':y} for x,y in b['items']],'out':b['out'],'notes':(b['note']+' ' if b['note'] else '')+'Күтілетін жауап: '+b['ans']})
                te+=[f"**{nm}: {tt} (сл. {c}), {b['mins']} минут.**"+(f' //[{LV[l]}]//' if l else ''),{'num':[f"**{x}:** "+' '.join(z if z[-1] in '?!.' else z+'.' for z in y) for x,y in b['items']]},b['out'].rstrip('.')+'.','{{'+b['ans']+'}}']+([b['note']] if b['note'] else [])
                stu.append('Рөлге кіріп, жұбымен сөйлеседі.' if b['pair'] else 'Топта рөл бөліседі, жауабын қорғайды.')
                if not b['pair']:
                    asz.append('Топ жұмысы – **2 балл**'); rub.append([f"Топ: {low(b['title'])}".rstrip('?')+('?' if b['title'][-1]=='?' else ''),2])
                    W.append((b['title'],'Топ жұмысы',lambda h,b=b: h.tb(['Топ',b['col']],[[e(x),''] for x,_ in b['items']],[28,72],14),l)); key.append((l,b['ans']))
            elif t=='Q':
                S.append({'t':'quote','art':nxt(b['art']),'text':b['text'],'by':b['by'],'notes':' '.join(x for x in(b['title']+'.',b['note'],' '.join(f'{x} {y}' for x,y in b['qa'])) if x)})
                te+=[f"**{b['title']} (сл. {c}).** //{b['text'].replace(chr(10),' / ')}// ({b['by']})."+(' '+b['note'] if b['note'] else '')]+([{'num':[x+' {{'+y+'}}' for x,y in b['qa']]}] if b['qa'] else []); stu.append('Үзіндіні мәнерлеп оқиды.')
            elif t=='M':
                S.append({'t':'myth','wrong':b['wrong'],'right':b['right'],'why':b['why']}); te+=[f"**Рас па, қате ме? (сл. {c})** //«{b['wrong']}»// {{{{Қате. {b['right'].rstrip('.')}. {b['why']}}}}}"]; stu.append('Пікірін дәлелдейді.')
            elif t=='3':
                S.append({'t':'trio','title':b['title'],'items':[{'art':x,'name':y,'text':z} for x,y,z in b['items']],'notes':b['note']}); te+=[f"**{b['title']} (сл. {c}).**",{'num':[f'**{y}:** {z}' for _,y,z in b['items']]}]+([b['note']] if b['note'] else [])
        r=[f'Слайд {f}–{len(S)}' if len(S)>f else f'Слайд {f}']+([f"Оқулық, {', '.join(dict.fromkeys(pg))}-бет"] if pg else [])+([f'Жұмыс парағы, {ws0}–{len(W)}-тапсырма' if len(W)>ws0 else f'Жұмыс парағы, {ws0}-тапсырма'] if len(W)>=ws0 else [])
        return te,list(dict.fromkeys(stu)) or ['Талқылауға қатысады.'],asz or ['Ауызша кері байланыс'],r
    t=[('0–5','5–18','18–33','33–45'),('0–3','3–18','18–43','43–45'),('0–3','','3–43','43–45')][2 if tz else bool(bz)]; ST=[]; act=[x for x in ('Мақсат бірге қойылады.',)]
    ST.append({'name':'Сабақ басы','time':t[0]+' мин','slides':'Слайд 1–3','teacher':['**Ұйымдастыру.** Сәлемдесу, оқу құралдарын дайындау.',f'**Ойлан (сл. 2):** //{ask[0]}// {{{{{ask[1]}}}}}','**Мақсат (сл. 3)** бірге қойылады.'],'student':['Болжам айтады, ойымен бөліседі.'],'assess':['**ҚБ:** «Бас бармақ»'],'res':['Слайд 1–3']})
    def stage(name,time,bl):
        te,stu,az,r=sec(bl); ST.append({'name':name,'time':time+' мин','slides':r[0],'teacher':te,'student':stu,'assess':az,'res':r})
    if bz:
        if not tz: stage('Қайталау',t[1],B1+B2)
        c=len(S)+1
        import tjb; X=tjb.X[cr['ex']+(bz if tz else f'b{bz}')]; S.append({'t':'idea','kicker':f'{X["time"]} минут','title':BN,'art':nxt(),'list':[f"{len(X['pts'])} тапсырма, {sum(X['pts'])} балл",'Алдымен өзің білетін тапсырманы орында','Соңында жұмысыңды қайта тексер'],'notes':'Парақ таратылады, оқулық жабылады. Екі нұсқа. Жауаптары '+BN[:3]+' файлының соңғы бетінде.'})
        ST.append({'name':BN,'time':t[2]+' мин','slides':f'Слайд {c}','teacher':['**Нұсқау.** Парақ таратылады, оқулық жабылады.',f"**{BN}, {X['time']} минут.** Екі нұсқа, {len(X['pts'])} тапсырма, {sum(X['pts'])} балл.",'Қиналған оқушыға тапсырма шарты қайта оқылады, жауабы айтылмайды.'],'student':['БЖБ-ны жеке орындайды.','Жұмысын қайта тексереді.'],'assess':[f"**{sum(X['pts'])} балл**, дескрипторы {BN[:3]} парағында"],'res':[f'{BN} парағы']})
        rub[:]=[[f'{BN}, {i+1}-тапсырма',v] for i,v in enumerate(X['pts'])]; m.QUIZ=quiz=[]
    else: stage(st[0],t[1],B1); stage(st[1],t[2],B2)
    c=len(S)+1; te=[]
    if quiz:
        S+=[{'t':'poll','q':q_,'opts':o,'ok':k_} for q_,o,k_ in quiz]; an='; '.join(f'{i+1} – {LET[k_]}' for i,(_,_,k_) in enumerate(quiz))
        te+=[f'**Жылдам тест (сл. {c}–{len(S)})** //[білу]//:',{'num':[q_+' {{'+o[k_]+'}}' for q_,o,k_ in quiz]}]; W.append(('Тест','Білу',lambda h: h.quiz(quiz),'')); key.append(('Тест',an)); rub.append([f'Тест ({len(quiz)} дұрыс – 2, {len(quiz)-2}–{len(quiz)-1} дұрыс – 1)',2])
    S.append({'t':'home','title':'Үй тапсырмасы','items':[[a_,b_] for a_,b_ in zip('ABC',home)]}); te.append(f'**Үй тапсырмасы (сл. {len(S)}):** '+' '.join(f'**{a_}** – {b_.rstrip(".")}.' for a_,b_ in zip('ABC',home)))
    rf=refl or [('Бағдаршам',[('light-g','Бәрін түсіндім'),('light-y','Сұрағым бар'),('light-r','Көмек керек')]),('Екі жұлдыз, бір тілек',['Не жақсы шықты?','Не ұнады?','Келесіде нені жақсартамын?']),('Шығу парағы',[('num-1','Бүгін не үйрендім?'),('num-2','Қандай сұрағым қалды?'),('num-3','Қайда қолданамын?')])][n%3]
    S.append({'t':'stars','title':rf[0],'items':[x if isinstance(x,str) else list(x) for x in rf[1]]}); te.append(f'**Рефлексия «{rf[0]}» (сл. {len(S)}).**')
    S.append(dict({'t':'bye','title':'Сау болыңдар!','art':bye or art},**({'quote':{'text':by[0],'by':by[1]}} if by else {})))
    ST.append({'name':'Бекіту, рефлексия' if quiz else 'Рефлексия','time':t[3]+' мин','slides':f'Слайд {c}–{len(S)}','teacher':te,'student':(['Тестке жауап береді.'] if quiz else [])+['Рефлексия айтады.'],'assess':(['Тест – **2 балл**'] if quiz else [])+['Өзін-өзі бағалау'],'res':[f'Слайд {c}–{len(S)}']+(['Жұмыс парағы, тест'] if quiz else [])})
    ks=[(f'{i+1}'+(f' ({l})' if l and l!='Тест' else ' (Тест)' if l else ''),v) for i,(l,v) in enumerate(key)]
    [x.update(fit=1) for x in S if x.get('art') in FIT and x['t']!='ask']; m.SLIDES=S; m.KM={'grade':5,'n':n,'bolim':m.BOLIM,'topic':m.TOPIC,'goals':['**'+re.sub(r'^([\d.]+)\s*',r'\1** – ',g)+(';' if i<len(G)-1 else '.') for i,g in enumerate(G)] or ['Тоқсан мақсаттарын қорытындылау.'],'aims':[x.rstrip('.')+(';' if i<len(aims)-1 else '.') for i,x in enumerate(third(aims))],'value':value,'stages':ST,'key':{'left':[f'**{a_}:** {{{{{v}}}}}' for a_,v in ks]},'rubric':rub}
    if tz: m.NOWS=True
    def WS(h):
        out=[]
        for i,(t1,t2,f,l) in enumerate(W):
            b=f(h)
            if i==0: b=f'<div class="row"><div class="grow">{b}</div><img class="pic sm" src="{h.img(art)}"></div>' if b.count('<th>')<3 else b
            out.append(h.W.task(i+1,t1,t2,b,'lv'+l) if l else h.W.task(i+1,t1,t2,b))
        return out,ks
    m.WS=WS
    m.CHECK=dict(q=[[x[0],x[1]+'-бет',x[2] if len(x)>2 else 'слайд, ҚМЖ, парақ'] for x in q] or [['Тура дәйексөз қолданылмады','–','–']],e=[list(x) for x in e_] or [['–','–','Күмәнді сөз байқалмады, бірақ толық оқып шығыңыз.']],a=[list(x) for x in a]+[['Ашық жауапты тапсырмалар','Жауап – үлгі. Мағынасы дұрыс басқа жауап та қабылданады.']],
        n=list(n_)+(['Мұғалім оқитын мәтінді өзіміз жаздық, оқулықтан алынбаған.'] if any(b['b']=='Y' for b in B1+B2) else [])+['Мысал сөйлемдердің дереккөзі көрсетілмесе, оларды өзіміз құрадық.','Құндылық атауын мектептің биылғы жоспарымен салыстырыңыз.','Суреттерді өзіміз салдық.'])
    return m
def third(a):  # «анықтаймын» → «анықтайды»: ҚМЖ үшін
    P3=dict(білімімді='білімін',жұмысымды='жұмысын',ойымды='ойын',пікірімді='пікірін',пікіріммен='пікірімен',әсерімді='әсерін',қатемді='қатесін',қатеммен='қатесімен',сезімімді='сезімін',болжамымды='болжамын',болжамым='болжамы',жазғанымды='жазғанын',үйренгенімді='үйренгенін',салыстыруымды='салыстыруын',өміріммен='өмірімен',тәжірибеммен='тәжірибесімен',сәтіммен='сәтімен',өлкеме='өлкесіне',сыныптасымның='сыныптасының',жерімді='жерін',сөзіммен='сөзімен',досыма='досына',өзім='өзі')
    def f(x):
        x=re.sub(r'(а|е|й|и|я)мын\b|(а|е|й|и)мін\b',lambda z:(z[1] or z[2])+('ды' if z[1] else 'ді'),x)
        return re.sub(r'\w+',lambda z:P3.get(z[0].lower(),z[0]),x)
    return [f(low(x)) for x in a]
# жазуы бар суреттер: слайдта қиылмай, толық көрінеді
FIT=set('s1_bye s1_greet s1_babies s1_link s1_listen s1_lost s2_ad s2_show s4_poster s5_blocks s5_letter s5_plan s7_colors s9_numbers s9_planets sa_quote sa_post sa_museum sa_letter sa_map tl_cover tl_chat'.split())
def ALL(pat='til'):
    import importlib,glob
    o=[]
    for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+f'/{pat}_s*.py')): o+=importlib.import_module(os.path.basename(f)[:-3]).LS
    return o
