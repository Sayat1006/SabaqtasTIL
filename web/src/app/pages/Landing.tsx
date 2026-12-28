import { useEffect, useState, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { Footer, Nav } from '../ui/Layout';
import { ALL, CONFIG, COURSES, SUBJECT, courseName } from '../lib/config';
import { findRow, hasPrices, rowNow, separateSum, usePrices, type Plan, type PriceRow } from '../lib/pricing';
import { publicReviews, type Review } from '../lib/reviews';
import { useAccount } from '../lib/account';
import { useFreeOffer } from '../lib/free';
import { loadLessons, type Lesson } from '../lib/data';

/* Басты бет. Сандар public/lessons.json-нан саналады, суреттер — нақты материалдың беттері (public/samples/samples.json).
   Жоқ нәрсе айтылмайды: дайын емес сабақ «дайын» деп көрсетілмейді, пікір тек әкімші бекіткен нақты пікір. */
const fmt = (n: number) => n.toLocaleString('ru-RU');
interface Smp { v: string; topic: string; kmzh: { pages: [string, number, number][] }; pres: { pages: [string, number, number][] }; ws: { pages: [string, number, number][] } }

const ART = { til: '/art/tl_cover.webp', adebiet: '/art/ad_cover.webp' } as const;
const LEAD = { til: 'Оқылым, тыңдалым, сөз мағынасы, емле мен тілдік бағдар.', adebiet: 'Ертегі, батырлар жыры, өлең мен әңгіме: мәтінмен жұмыс, кейіпкер, көркемдегіш құрал.' } as const;

const FAQ: [string, string][] = [
  ['Материал қай бағдарлама бойынша жасалады?', 'Тақырып пен оқу мақсаттары күнтізбелік-тақырыптық жоспардан алынады. Әр ҚМЖ-да мақсаттың коды көрсетіледі.'],
  ['Шығарманың толық мәтіні бар ма?', 'Авторлық құқықпен қорғалған мәтін толық қойылмайды. Оның орнына оқулықтың беті көрсетіледі, ал дәйексөздің дереккөзі жазылады.'],
  ['ҚМЖ-ны өзгертуге бола ма?', 'Иә. ҚМЖ Word (docx) форматында жүктеледі, кез келген жерін өзгерте аласыз.'],
  ['Интерактивті тақта болмаса ше?', 'Компьютер мен проектор жеткілікті. Слайдты PowerPoint-те де көрсетуге болады.'],
  ['Мектепте телефонға рұқсат жоқ. Не істеймін?', 'Оқушыларға қағаз карточка басып шығарасыз. Олар карточканы көтереді, сіз телефоныңыздың камерасымен жауаптарды санап шығасыз.'],
  ['Оқушылар тіркелуі керек пе?', 'Жоқ. Оқушы QR-кодты сканерлейді немесе тақтадағы кодты жазады.'],
];

/** «дайын» деген сөз тек нақты санмен: толық біткен курс пен жасалып жатқан курс бөлек айтылады */
function stateOf(ls: Lesson[]) {
  const ready = ls.filter((l) => l.kmzh).length, bjb = ls.filter((l) => l.sa && /БЖБ/.test(l.topic)).length, tjb = ls.filter((l) => l.sa && /ТЖБ/.test(l.topic)).length;
  return ready === ls.length ? { full: true, text: `Бүкіл жылы дайын: ${ready} сабақ, ${bjb} БЖБ, ${tjb} ТЖБ.` } : { full: false, text: `Әзірге ${ready} сабақ дайын, жылдық жоспарда ${ls.length}. Қалғаны ретімен қосылады.` };
}

type Pics = Record<string, string>;
type Group = [from: number, to: number, title: string, text: string];
type YearData = { groups?: Record<string, Group[]> } & { [v: string]: Pics };
const topics = (s: Lesson[]) => [...new Set(s.map((l) => l.topic.replace(/\.? ?(БЖБ|ТЖБ) №\d+/, '').trim()).filter((t) => t && !/^Нәтиже сабақ/.test(t)))].join(' · ');

/** Толық біткен курстардың жылы: пән → тоқсан → бөлімдер не шығармалар (слайдымен) */
function Year({ full, of, data }: { full: string[]; of: (v: string) => Lesson[]; data: YearData }) {
  const [pick, setV] = useState(full[0]);
  const v = full.includes(pick) ? pick : full[0], ls = of(v), pics = data[v], groups = data.groups?.[v];
  const terms = [...new Set(ls.map((l) => l.term))];
  const [term, setTerm] = useState(terms[0]);
  const rows = ls.filter((l) => l.term === term), sects = groups
    ? groups.map(([a, b, title, text]) => ({ title, text, s: rows.filter((l) => l.n >= a && l.n <= b) })).filter((x) => x.s.length)
    : [...new Set(rows.map((l) => l.bolim))].map((b) => { const s = rows.filter((l) => l.bolim === b); return { title: b, text: topics(s), s }; });
  const exams = rows.flatMap((l) => l.topic.match(/(БЖБ|ТЖБ) №\d+/) || []).filter((x) => x.length > 3);
  return (
    <section className="container tl-year" aria-labelledby="tl-year">
      <h2 className="t-title" id="tl-year">Бүкіл оқу жылы дайын</h2>
      <p className="t-sub">{courseName(v)}: {ls.length} сабақ, әрқайсысының өз ҚМЖ-сы мен слайды бар.</p>
      {full.length > 1 && <div className="tl-kit__tabs tl-year__subj" role="group" aria-label="Пән">{full.map((x) => <button key={x} type="button" aria-pressed={x === v} onClick={() => setV(x)}>{SUBJECT[COURSES.find((c) => c.id === x)!.subj].name}</button>)}</div>}
      <div className="tl-kit__tabs" role="group" aria-label="Тоқсан">{terms.map((t) => <button key={t} type="button" aria-pressed={t === term} onClick={() => setTerm(t)}>{t}-тоқсан</button>)}</div>
      <div className={`tl-year__grid tl-year__grid--${sects.length}`} key={v + term}>
        {sects.map(({ title, text, s }) => { const p = s.find((l) => pics[l.n]); return (
          <article key={s[0].n}>
            {p && <img src={'/pv/' + pics[p.n]} width={1200} height={675} loading="lazy" alt={`${p.n}-сабақтың слайды: ${p.topic}`} />}
            <small>{s[0].n}–{s[s.length - 1].n}-сабақ</small>
            <h3>{title}</h3>
            <p>{text}</p>
          </article>); })}
      </div>
      {exams.length > 0 && <div className="tl-exam"><img src={v.startsWith('til') ? '/assets/live/bjb.webp' : '/assets/live/bjb-ad.webp'} width={420} height={310} alt="" loading="lazy" /><div><h3>{exams.join(', ').replace(/ №/g, '\u00a0№')}</h3><p>Екі нұсқадан, балл қою кестесі мен жауап кілті бірге. Басып шығаруға дайын.</p></div></div>}
    </section>
  );
}

function Price({ rows, plan }: { rows: PriceRow[]; plan: Plan }) {
  if (!hasPrices(rows, plan)) return null;
  const all = rowNow(findRow(rows, plan, ALL)), save = all.now != null ? separateSum(rows, plan) - all.now : 0, per = plan === 'month' ? 'айына' : 'жылына';
  const card = (k: string, now: number, old: number | null, t: string, best?: ReactNode) => (
    <div key={k} className={`lp-price__card${best ? ' lp-price__card--y' : ''}`}>{best}{old != null && <s className="lp-price__old">{fmt(old)} ₸</s>}<b className="tabular">{fmt(now)} ₸</b><span>{t}</span></div>);
  return <>{COURSES.map((c) => { const p = rowNow(findRow(rows, plan, c.id)); return card(c.id, p.now!, p.old, `${per}, ${c.label}`); })}
    {all.now != null && card(ALL, all.now, all.old, `${per}, екі пән бірге`, save > 0 ? <em>{fmt(save)} ₸ үнем</em> : <em>Екі пән</em>)}</>;
}

export default function Landing() {
  const { session } = useAccount();
  const prices = usePrices(), offer = useFreeOffer();
  const [reviews, setReviews] = useState<Review[]>([]);
  const [lessons, setLessons] = useState<Lesson[]>([]);
  const [smp, setSmp] = useState<Smp[]>([]);
  const [cur, setCur] = useState(0);
  const [year, setYear] = useState<YearData>({});
  useEffect(() => {
    document.title = 'SABAQTAS Тіл';
    if (CONFIG.ready) publicReviews().then(setReviews).catch(() => {});
    loadLessons().then(setLessons).catch(() => {});
    fetch('/samples/samples.json').then((r) => r.json()).then(setSmp).catch(() => {});
    fetch('/samples/year.json').then((r) => r.json()).then(setYear).catch(() => {});
  }, []);
  const s = smp[cur];
  const of = (v: string) => lessons.filter((l) => l.v === v);
  const full = COURSES.map((c) => c.id).filter((v) => year[v] && of(v).length && stateOf(of(v)).full);
  const priced = hasPrices(prices, 'month') || hasPrices(prices, 'year');
  const cta = <Link className="btn btn--lg btn--primary" to={session ? '/app' : '/app?signup'}>{session ? 'Кабинетке өту' : offer.cta}</Link>;

  return (
    <div className="shell landing">
      <Nav plain>
        <Link className="nav__link nav__hide-sm" to="/samples">Үлгілер</Link>
        <a className="nav__link nav__hide-sm" href="#baga">Бағасы</a>
        <Link className="btn btn--sm btn--primary" to="/app">{session ? 'Кабинет' : 'Кіру'}</Link>
      </Nav>

      <main>
        <section className="tl-hero">
          <img className="tl-hero__art" src={ART.adebiet} alt="" width={1600} height={1000} fetchPriority="high" />
          <div className="container tl-hero__in">
            <p className="tl-hero__eye rise">Қазақ тілі мен әдебиеті мұғаліміне</p>
            <h1 className="t-display rise rise-1">Сабаққа<br />дайын келіңіз.</h1>
            <p className="tl-hero__sub rise rise-2">ҚМЖ, слайд, жұмыс парағы мен БЖБ бір жерде. Жүктеп аласыз немесе сабақты осы жерден тақтада өткізесіз.</p>
            <div className="tl-hero__cta rise rise-3">{cta}<Link className="tl-hero__more" to="/samples">Тіркелмей көру</Link></div>
          </div>
        </section>

        <section className="container tl-subj" aria-label="Пәндер">
          {COURSES.map((c) => (
            <Link key={c.id} to={'/samples#' + c.id} className={`tl-card tl-card--${c.subj}`}>
              <img src={c.subj === 'adebiet' ? '/art/ad_khan.webp' : ART.til} alt="" loading="lazy" width={1600} height={1000} />
              <div>
                <h2>{SUBJECT[c.subj].name}</h2>
                <p>{LEAD[c.subj]}</p>
                {of(c.id).length > 0 && <small>{c.grade}-сынып. {stateOf(of(c.id)).text}</small>}
              </div>
            </Link>
          ))}
        </section>

        {full.length > 0 && <Year full={full} of={of} data={year} />}

        {s && (
          <section className="container tl-kit">
            <h2 className="t-title">Бір сабақтың толық жинағы</h2>
            <div className="tl-kit__tabs" role="group" aria-label="Пән">{smp.map((x, i) => <button key={x.v} type="button" aria-pressed={i === cur} onClick={() => setCur(i)}>{courseName(x.v)}</button>)}</div>
            <p className="t-sub">«{s.topic}»</p>
            <div className="tl-kit__desk" key={s.v}>
              <figure className="tl-doc tl-doc--l"><img src={'/pv/' + s.kmzh.pages[0][0]} width={s.kmzh.pages[0][1]} height={s.kmzh.pages[0][2]} alt="ҚМЖ-ның бірінші беті" loading="lazy" /><figcaption>ҚМЖ, Word</figcaption></figure>
              <figure className="tl-board"><img src={'/pv/' + s.pres.pages[0][0]} width={s.pres.pages[0][1]} height={s.pres.pages[0][2]} alt="Сабақтың бірінші слайды" loading="lazy" /><figcaption>{s.pres.pages.length} слайд, PowerPoint</figcaption></figure>
              <figure className="tl-doc tl-doc--r"><img src={'/pv/' + s.ws.pages[0][0]} width={s.ws.pages[0][1]} height={s.ws.pages[0][2]} alt="Жұмыс парағының бірінші беті" loading="lazy" /><figcaption>Жұмыс парағы, PDF</figcaption></figure>
            </div>
            <Link className="link link--more" to={'/samples#' + s.v}>Барлық бетін көру</Link>
          </section>
        )}

        <section className="tl-live" aria-labelledby="tl-live">
          <div className="container">
            <h2 className="t-title" id="tl-live">Сабақты осы жерден өткізесіз</h2>
            <p className="t-sub">Компьютер мен проектор жеткілікті. Ештеңе орнатудың керегі жоқ.</p>
            <div className="tl-live__row">
              <figure className="tl-live__stage"><img className="tl-live__board" src="/assets/live/slide.webp" width={1600} height={900} loading="lazy" alt="Тақтадағы слайд: астында сабақ кезеңі, қалам, таймер, оқушы таңдау" /><img className="tl-live__ph" src="/assets/live/remote.webp" width={640} height={1090} loading="lazy" alt="Мұғалімнің телефоны: слайдтың жазбасы мен «Әрі қарай» түймесі" /></figure>
              <div><h3>Телефоныңыз – пульт</h3><p>Слайдты сынып ішінде жүріп ауыстырасыз. Жазбаңыз бен дұрыс жауап тек сіздің телефоныңызда көрінеді.</p></div>
            </div>
            <div className="tl-live__row tl-live__row--r">
              <figure className="tl-live__stage"><img className="tl-live__board" src="/assets/live/ans.webp" width={1600} height={900} loading="lazy" alt="Тақтадағы сұрақ: әр жауаптың пайызы мен дұрысы" /><img className="tl-live__ph" src="/assets/live/pupil.webp" width={640} height={1090} loading="lazy" alt="Оқушының телефоны: төрт жауаптың бірі таңдалған" /></figure>
              <div><h3>Кім түсінгені бірден көрінеді</h3><p>Оқушы тіркелмейді: QR-кодты ашып, атын жазады да, жауап береді. Телефон болмаса, қағаз карточка көтереді.</p></div>
            </div>
          </div>
        </section>

        {reviews.length > 0 && (
          <section className="lp-rv container" aria-label="Мұғалімдердің пікірі">
            <h2 className="t-title">Мұғалімдер не дейді</h2>
            <div className="lp-rv__grid">
              {reviews.slice(0, 3).map((r) => (
                <figure key={r.id} className="lp-rv__card">
                  <blockquote>«{r.text}»</blockquote>
                  <figcaption><b>{r.name}</b>{r.school && <span>{r.school}</span>}</figcaption>
                </figure>
              ))}
            </div>
          </section>
        )}

        <section className="lp-price container" id="baga" aria-label="Бағасы">
          <h2 className="t-title">Бағасы</h2>
          <p className="t-sub">{offer.text}</p>
          {priced ? (['month', 'year'] as Plan[]).map((p) => hasPrices(prices, p) && <div key={p} className="lp-price__cards"><Price rows={prices} plan={p} /></div>)
            : <p className="lp-inc">Жазылым бағасы сайт ашылғанда жарияланады.</p>}
          {cta}
        </section>

        <section className="lp-faq container">
          <h2 className="t-title">Жиі қойылатын сұрақтар</h2>
          <div className="lp-faq__list">{FAQ.map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}</div>
          {CONFIG.whatsapp && <a className="link link--more" href={`https://wa.me/${CONFIG.whatsapp}`} target="_blank" rel="noopener">Сұрағыңыз бар ма? WhatsApp</a>}
        </section>
      </main>

      <Footer>
        {CONFIG.whatsapp && <a href={`https://wa.me/${CONFIG.whatsapp}`} target="_blank" rel="noopener">WhatsApp</a>}
        {CONFIG.telegram && <a href={`https://t.me/${CONFIG.telegram}`} target="_blank" rel="noopener">Telegram</a>}
      </Footer>
    </div>
  );
}
