import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAccount } from '../../lib/account';
import { courseShort, sortCourses, week } from '../../lib/config';
import { dm, downloadFile, type Lesson } from '../../lib/data';
import { IcBusy, IcChevronL, IcChevronR, IcDone, IcKmzh, IcList, IcLock, IcSearch } from '../../ui/icons';
import { Segmented, useToast } from '../../ui/kit';
import { keyOf } from '../../lib/next';
import LessonActions from './LessonActions';
import { Thumb } from '../../ui/Fam';
import { famOfLesson, famName, isReady } from '../../lib/topic';
import Pack from './WeekPack';
import { monOf, sunOf, weekAt, weekName, weekTag, weeksOf } from '../../lib/weeks';

const DOW = ['Дс', 'Сс', 'Ср', 'Бс', 'Жм', 'Сб', 'Жс'];
const dowOf = (d: string) => DOW[((Date.parse(d) / 864e5 + 3) % 7 + 7) % 7];
/** пән осы кіргенде ғана есте қалады: келесі жолы жақын сабақтың пәні ашылады */
export const ses = { get: () => { try { return sessionStorage.getItem('fs-g') || ''; } catch { return ''; } }, set: (g: string) => { try { sessionStorage.setItem('fs-g', g); } catch { /* */ } } };
const store = { get: (k: string, d: string) => { try { return localStorage.getItem(k) ?? d; } catch { return d; } }, set: (k: string, v: string) => { try { localStorage.setItem(k, v); } catch { /* жеке режим */ } } };

/** Сабақтар: «Апта» (карточкалар) және «Тақырыптар» (тоқсан бойынша бүкіл ҚТЖ, іздеу, БЖБ мен ТЖБ) */
export default function Lessons({ lessons, first, onView, onLock, onClasses, sel, onSelect }: {
  lessons: Lesson[]; /** жақын сабақтың пәні */ first: string; onView: (l: Lesson) => void; onLock: (course: string) => void; onClasses: () => void;
  /** кең экран: таңдалған сабақ оң жақта ашылады */ sel?: string | null; onSelect?: (l: Lesson | null, auto?: boolean) => void;
}) {
  const { profile, subOf } = useAccount();
  const mine = sortCourses(profile?.courses || []);

  const [mode, setMode] = useState<'week' | 'all'>(() => (store.get('fs-mode', 'week') === 'all' ? 'all' : 'week'));
  const [grade, setGrade] = useState<string>(ses.get);
  const [query, setQuery] = useState('');
  const [examOnly, setExamOnly] = useState(false);
  const [open, setOpen] = useState<string | null>(null);
  const g = mine.includes(grade) ? grade : mine.includes(first) ? first : mine[0];
  const w = week();
  const all = useMemo(() => lessons.filter((l) => l.v === g), [lessons, g]);
  // қолмен таңдалған апта мен тоқсан; таңдалмаса — жақын сабақтікі
  const [monBy, setMon] = useState<Record<string, string>>({}), [termBy, setTerm] = useState<Record<string, number>>({});
  const mon = monBy[g] || weekAt(all, w.today);
  const near = all.find((l) => l.date >= w.today) || all[all.length - 1], term = termBy[g] || near?.term || 1;
  const { shown, terms } = useMemo(() => ({ shown: all.filter((l) => monOf(l.date) === mon), terms: all.filter((l) => l.term === term) }), [all, mon, term]);

  if (!mine.length) {
    return (
      <div className="need rise">
        <h3>Пәніңіз бен сыныбыңызды таңдаңыз</h3>
        <p>Нені оқытатыныңызды белгілесеңіз, кабинетте тек соның сабақтары шығады.</p>
        <button className="btn btn--primary" type="button" onClick={onClasses}>Таңдау</button>
      </div>
    );
  }
  const vs = [g], sub = subOf(g);
  const pick = (x: string) => { setGrade(x); ses.set(x); setOpen(null); };
  const switchMode = (m: 'week' | 'all') => { setMode(m); store.set('fs-mode', m); };

  return (
    <section className="lessons">
      <div className="tabs" role="tablist">
        <button type="button" role="tab" aria-selected={mode === 'week'} onClick={() => switchMode('week')}>Апта</button>
        <button type="button" role="tab" aria-selected={mode === 'all'} onClick={() => switchMode('all')}>Тақырыптар</button>
      </div>
      {(mine.length > 1 || !sub) && (
        <div className="lessons__bar">
          {mine.length > 1 && <Segmented label="Пән" value={g} onChange={pick} items={mine.map((x) => ({ value: x, label: courseShort(x) }))} />}
          {!sub && <button className="link lessons__lock" type="button" onClick={() => onLock(g)}><IcLock width={13} height={13} />Бұл пәнге жазылым жоқ</button>}
        </div>
      )}

      {mode === 'week' ? (
        <WeekView key={g} shown={shown} weeks={weeksOf(all)} mon={mon} setMon={(m) => setMon({ ...monBy, [g]: m })} today={w.today} onView={onView} onAll={() => switchMode('all')} sel={sel} onSelect={onSelect} />
      ) : (
        <AllView key={g} lessons={lessons} vs={vs} w={w} term={term} setTerm={(t) => setTerm({ ...termBy, [g]: t })} query={query} setQuery={setQuery} examOnly={examOnly} setExamOnly={setExamOnly} open={open} setOpen={(k) => { setOpen(k); const l = k && lessons.find((x) => `${x.v}|${x.n}` === k); if (l) onSelect?.(l); }} onView={onView} onLock={onLock} sel={sel} onSelect={onSelect}
          others={mine.filter((x) => x !== g)} onOther={(l) => { setGrade(l.v); ses.set(l.v); const k = `${l.v}|${l.n}`; setOpen(k); onSelect?.(l); }} />
      )}

      <div className="tools" aria-label="Құралдар">
        {/* тоқсан архиві тегін кезеңнің файл шегіне сыймайды, сондықтан жазылыммен ғана */}
        {mode === 'week' ? <Pack key={mon} lessons={shown} title="Апта файлдары" file={`${g}_${dm(mon)}-${dm(sunOf(mon))}`} />
          : sub && !sub.trial && !sub.free && <Pack key={term} lessons={terms} title={`${term}-тоқсан файлдары`} file={`${g}_${term}-toqsan`} />}
        <KtzhBtn v={g} locked={!sub} onLock={() => onLock(g)} />
        <Link className="tool" to="/class"><IcList /><span><b>Оқушыларым</b><small>Тізім, карточка, қорытынды</small></span></Link>
      </div>
    </section>
  );
}

/** Курстың жылдық ҚТЖ-сын жүктеу (жазылыммен; жүктеу шегіне кірмейді) */
function KtzhBtn({ v, locked, onLock }: { v: string; locked: boolean; onLock: () => void }) {
  const toast = useToast();
  const [st, setSt] = useState<'idle' | 'busy' | 'done'>('idle');
  const run = async () => {
    setSt('busy');
    try { await downloadFile(v, 0, 'ktzh'); setSt('done'); setTimeout(() => setSt('idle'), 2200); }
    catch (e) { toast((e as Error).message); setSt('idle'); }
  };
  return (
    <button className="tool" type="button" onClick={locked ? onLock : run} disabled={st === 'busy'} title={locked ? 'Жазылыммен ашылады' : 'Күнтізбелік-тақырыптық жоспар (Word)'}>
      {locked ? <IcLock /> : st === 'busy' ? <IcBusy className="spin" /> : st === 'done' ? <IcDone /> : <IcKmzh />}
      <span><b>ҚТЖ жүктеу</b><small>{courseShort(v)}, жылдық жоспар</small></span>
    </button>
  );
}

type W = ReturnType<typeof week>;

function WeekView({ shown, weeks, mon, setMon, today, onView, onAll, sel, onSelect }: {
  shown: Lesson[]; /** сабағы бар апталар */ weeks: string[]; mon: string; setMon: (m: string) => void; today: string; onView: (l: Lesson) => void; onAll: () => void;
  sel?: string | null; onSelect?: (l: Lesson | null, auto?: boolean) => void;
}) {
  const act = onSelect || onView; // кең экран: оң жақ панельде, телефон: қарау терезесінде (тақта мен жүктеу сол жерде)
  const prev = weeks.filter((x) => x < mon).pop(), next = weeks.find((x) => x > mon);
  // кең экранда: көрсетілген сабақтардың бірі әрқашан таңдаулы (бүгінгісі не біріншісі)
  useEffect(() => {
    if (!onSelect || shown.some((l) => keyOf(l) === sel)) return;
    onSelect(shown.find((l) => l.date >= today) || shown[0] || null, true);
  }, [shown.map(keyOf).join()]); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <>
      <div className="wk">
        <button type="button" className="wk__b" disabled={!prev} onClick={() => prev && setMon(prev)} aria-label="Алдыңғы апта"><IcChevronL /></button>
        <p aria-live="polite"><b>{weekName(mon)}</b>{weekTag(mon, today) && <small>{weekTag(mon, today)}</small>}</p>
        <button type="button" className="wk__b" disabled={!next} onClick={() => next && setMon(next)} aria-label="Келесі апта"><IcChevronR /></button>
      </div>
      {!shown.length ? (
        <div className="empty">Бұл аптада сабақ жоқ. <button className="link" type="button" onClick={onAll}>Тақырыптар</button></div>
      ) : (
        <div className="cards">
          {shown.map((l, i) => (
            <article key={l.v + l.n} className={`card rise${l.date === today ? ' card--today' : ''} card--pick${sel === keyOf(l) ? ' card--sel' : ''}`} style={{ animationDelay: `${i * 0.05}s` }}
              onClick={(e) => { if (!(e.target as HTMLElement).closest('a, button')) act(l); }}>
              <div className="card__date"><b>{+l.date.slice(8)}</b><span>{dowOf(l.date)}</span></div>
              <div className="card__body">
                <h3><button type="button" onClick={() => act(l)}>{l.topic}</button></h3>
                <small>№{l.disp} · {l.sub || l.bolim}</small>
              </div>
              <Thumb l={l} />
            </article>
          ))}
        </div>
      )}
    </>
  );
}

function AllView({ lessons, vs, w, term, setTerm, query, setQuery, examOnly, setExamOnly, open, setOpen, onView, onLock, sel, others, onOther, onSelect }: {
  lessons: Lesson[]; vs: string[]; w: W; term: number; setTerm: (t: number) => void; query: string; setQuery: (s: string) => void; examOnly: boolean; setExamOnly: (b: boolean) => void;
  open: string | null; setOpen: (k: string | null) => void; onView: (l: Lesson) => void; onLock: (course: string) => void; sel?: string | null;
  others: string[]; onOther: (l: Lesson) => void; onSelect?: (l: Lesson | null, auto?: boolean) => void;
}) {
  const q = query.trim().toLowerCase();
  const exams = lessons.filter((l) => vs.includes(l.v) && l.exam).length;
  const now = useRef<HTMLDivElement>(null);
  const [flip, setFlip] = useState<Record<string, boolean>>({}); // қолмен ашқан-жапқан бөлімдер
  useEffect(() => { if (!q && !examOnly) now.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  const firstNow = lessons.find((l) => vs.includes(l.v) && l.date >= w.from); // осы аптаның, демалыста — келесі сабақ
  const whole = !!q || examOnly, terms = [...new Set(lessons.filter((l) => vs.includes(l.v)).map((l) => l.term))];
  const hay = (l: Lesson) => `${l.disp} ${l.topic} ${l.sub || ''}`.toLowerCase();
  // кең экранда «Тақырыптар» ашылғанда да панель бос тұрмасын — осы аптаның сабағы
  useEffect(() => { if (onSelect && !sel && firstNow) onSelect(firstNow, true); }, [firstNow?.v, firstNow?.n]); // eslint-disable-line react-hooks/exhaustive-deps
  let hits = 0;
  const lists = vs.map((v) => {
    const rows = lessons.filter((l) => l.v === v && (!q || hay(l).includes(q)) && (!examOnly || l.exam) && (whole || l.term === term));
    hits += rows.length;
    // бөлімдер: қатар тұрған бір бөлімнің сабақтары
    const sects: { bol: string; rows: Lesson[] }[] = [];
    for (const l of rows) { const last = sects[sects.length - 1]; if (last && last.bol === l.bolim) last.rows.push(l); else sects.push({ bol: l.bolim, rows: [l] }); }
    const at = sects.findIndex((s) => s.rows.some((l) => l === firstNow)), cur = Math.max(0, at);
    return (
      <div key={v}>
        {sects.map((s, si) => {
          const id = `${v}|${s.rows[0].n}`, all = whole, isCur = si === cur;
          const opened = all || (flip[id] ?? (isCur || (!onSelect && s.rows.some((l) => open === `${l.v}|${l.n}`))));
          return (
            <section key={id} className={`sect fam--${famOfLesson(s.rows[0])}`}>
              {!q && <button type="button" className="sect__head" aria-expanded={opened} disabled={all} onClick={() => setFlip((f) => ({ ...f, [id]: !opened }))} title={famName(famOfLesson(s.rows[0]))}>
                <b>{s.bol}</b><span className={si === at && !all ? 'on' : ''}>{si === at && !all ? 'қазір' : `${s.rows.length} сабақ`}</span><i className="topic__chev" aria-hidden />
              </button>}
              {opened && <div className="sect__list">{s.rows.map((l) => {
                const k = `${l.v}|${l.n}`, isNow = l.date >= w.from && l.date <= w.to, isOpen = !onSelect && open === k;
                return (
                  <div key={k} className={`topic${isOpen ? ' topic--open' : ''}${isNow ? ' topic--now' : ''}${sel === k ? ' topic--sel' : ''}`} ref={firstNow === l ? now : undefined}>
                    {/* кең экранда сабақ оң жақта ашылады, телефонда — осы жерде */}
                    <button className="topic__head" type="button" {...(onSelect ? { 'aria-pressed': sel === k } : { 'aria-expanded': isOpen })} onClick={() => setOpen(!onSelect && isOpen ? null : k)}>
                      <span className="topic__n tabular">{l.disp}</span><Thumb l={l} />
                      <span className="topic__t">{l.topic}{(l.sub || !isReady(l)) && <small className="topic__sub">{isReady(l) ? l.sub : 'Әзірленуде'}</small>}</span>
                      <span className="topic__d tabular">{isNow ? 'осы апта' : dm(l.date)}</span>
                      {!onSelect && <i className="topic__chev" aria-hidden />}
                    </button>
                    {!onSelect && <div className="topic__body"><div>{isOpen && <LessonActions l={l} onView={onView} onLock={onLock} />}</div></div>}
                  </div>
                );
              })}</div>}
            </section>
          );
        })}
      </div>
    );
  });
  return (
    <>
      <label className="search"><IcSearch /><input type="search" placeholder="Тақырыпты немесе нөмірін іздеу" value={query} onChange={(e) => setQuery(e.target.value)} autoComplete="off" aria-label="Іздеу" /></label>
      {exams > 0 && (
        <button className="filter" type="button" aria-pressed={examOnly} onClick={() => setExamOnly(!examOnly)}>БЖБ мен ТЖБ <b>{exams}</b></button>
      )}
      {!whole && terms.length > 1 && <Segmented label="Тоқсан" value={term} onChange={setTerm} items={terms.map((t) => ({ value: t, label: `${t}-тоқсан` }))} />}
      {!hits && q && <div className="empty">Бұл пәнде табылмады.</div>}
      <div className="topics">{lists}</div>
      {q && (() => {
        const more = lessons.filter((l) => others.includes(l.v) && hay(l).includes(q)).slice(0, 12);
        return more.length > 0 && (
          <div className="topics topics--other">
            <h4 className="topics__bol">Басқа пәнде · {more.length}</h4>
            {more.map((l) => (
              <button key={l.v + l.n} type="button" className="topic__head topic__head--other" onClick={() => onOther(l)}>
                <span className="topic__n tabular">{l.disp}</span><span className="topic__t">{l.topic}</span><span className="topic__d tabular">{courseShort(l.v)}</span>
              </button>
            ))}
          </div>
        );
      })()}
      {!hits && !q && <div className="empty">Ештеңе табылмады.</div>}
    </>
  );
}
