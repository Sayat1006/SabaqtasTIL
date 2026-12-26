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

const STEPS: [string, string, string][] = [
  ['Сабаққа дейін', 'Құжаттарды жүктейсіз', 'ҚМЖ, слайд, жұмыс парағы. Аты-жөніңіз ҚМЖ-ға өзі жазылады.'],
  ['Сабақ үстінде', 'Тақтада ашасыз', 'Слайд пен уақыт тақтада тұрады, телефоныңыз пульт болады.'],
  ['Сабақтан кейін', 'Кім түсінгенін көресіз', 'Оқушы телефонмен не қағаз карточкамен жауап береді, қорытындысы бірден шығады.'],
];
const FAQ: [string, string][] = [
  ['Материал қай бағдарлама бойынша жасалады?', 'Тақырып пен оқу мақсаттары күнтізбелік-тақырыптық жоспардан алынады. Әр ҚМЖ-да мақсаттың коды көрсетіледі.'],
  ['Шығарманың толық мәтіні бар ма?', 'Авторлық құқықпен қорғалған мәтін толық қойылмайды. Оның орнына оқулықтың беті көрсетіледі, ал дәйексөздің дереккөзі жазылады.'],
  ['ҚМЖ-ны өзгертуге бола ма?', 'Иә. ҚМЖ Word (docx) форматында жүктеледі, кез келген жерін өзгерте аласыз.'],
  ['Интерактивті тақта болмаса ше?', 'Компьютер мен проектор жеткілікті. Слайдты PowerPoint-те де көрсетуге болады.'],
  ['Мектепте телефонға рұқсат жоқ. Не істеймін?', 'Оқушыларға қағаз карточка басып шығарасыз. Олар карточканы көтереді, сіз телефоныңыздың камерасымен жауаптарды санап шығасыз.'],
  ['Оқушылар тіркелуі керек пе?', 'Жоқ. Оқушы QR-кодты сканерлейді немесе тақтадағы кодты жазады.'],
];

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
  useEffect(() => {
    document.title = 'SABAQTAS Тіл';
    if (CONFIG.ready) publicReviews().then(setReviews).catch(() => {});
    loadLessons().then(setLessons).catch(() => {});
    fetch('/samples/samples.json').then((r) => r.json()).then(setSmp).catch(() => {});
  }, []);
  const s = smp[cur];
  const ready = (v: string) => lessons.filter((l) => l.v === v && l.kmzh).length;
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
                {lessons.length > 0 && <small>{c.grade}-сынып. Жылдық жоспарда {lessons.filter((l) => l.v === c.id).length} сабақ, материалы дайыны әзірге {ready(c.id)}. Қалғаны ретімен қосылады.</small>}
              </div>
            </Link>
          ))}
        </section>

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

        <section className="lp-why container">
          <h2 className="t-title">Қалай жұмыс істейді</h2>
          <ol className="lp-steps">{STEPS.map(([k, h, d]) => <li key={k}><small>{k}</small><h3>{h}</h3><p>{d}</p></li>)}</ol>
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
