import { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { useAccount } from '../lib/account';
import { AccountNav, Footer } from '../ui/Layout';
import { Segmented } from '../ui/kit';
import { GRADES, courseShort } from '../lib/config';
import { MAX_CARDS, grid } from '../lib/markers';
import { share, weak, type Student } from '../lib/lesson';
import { deleteClass, deleteHomework, deleteHwAnswer, deleteReport, flushReports, hwUrl, loadClasses, loadHomeworks, loadReports, saveClass, type ClassRow, type HwAnswer, type HwRow, type ReportRow } from '../lib/school';
import { shortName } from '../lib/names';
import './school.css';


/* /class — мұғалімнің сыныптары: тізім, қағаз карточкалар, сабақ қорытындылары, үй тапсырмаларының нәтижесі */

type Tab = 'classes' | 'reports' | 'home';
const day = (s: string) => new Date(s).toLocaleDateString('ru-RU', { timeZone: 'Asia/Almaty', day: '2-digit', month: '2-digit', year: 'numeric' });
const pct = (k: number | null) => (k === null ? '—' : Math.round(k * 100) + '%');
const clean = (s: string) => s.replace(/\*\*/g, '');
const board = (v: string, n: number) => `/board?v=${encodeURIComponent(v)}&n=${n}`;
export default function School() {
  const { session, ready } = useAccount();
  const uid = session?.user.id;
  const [sp, setSp] = useSearchParams();
  const tab = (['classes', 'reports', 'home'].includes(sp.get('t') || '') ? sp.get('t') : 'classes') as Tab;
  const [classes, setClasses] = useState<ClassRow[] | null>(null);
  const [reports, setReports] = useState<ReportRow[]>([]);
  const [hw, setHw] = useState<{ list: HwRow[]; answers: HwAnswer[] }>({ list: [], answers: [] });
  const [err, setErr] = useState(false);
  const [print, setPrint] = useState<Student[] | null>(null);
  const load = async () => { if (!uid) return; setErr(false); try { await flushReports(uid); const [c, r, h] = await Promise.all([loadClasses(), loadReports(), loadHomeworks()]); setClasses(c); setReports(r); setHw(h); } catch { setErr(true); } };
  useEffect(() => { document.title = 'Оқушыларым · SABAQTAS'; void load(); }, [uid]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { if (!print) return; const f = () => setPrint(null); addEventListener('afterprint', f); const t = setTimeout(() => window.print(), 200); return () => { clearTimeout(t); removeEventListener('afterprint', f); }; }, [print]);
  const cname = (id: string | null) => classes?.find((c) => c.id === id)?.name || 'Тізімсіз';
  return (
    <>
      <div className="shell sch">
        <AccountNav />
        <main className="container sch__main">
          <h1 className="t-title">Оқушыларым</h1>
          {ready && !session ? <p className="t-muted">Бұл бет кабинетке кіргеннен кейін ашылады. <Link to="/app">Кіру</Link></p>
            : err ? <p>Деректер жүктелмеді. <button type="button" className="link" onClick={load}>Қайталау</button></p>
            : !classes ? <p className="t-muted">Жүктелуде…</p> : <>
              <Segmented label="Бөлім" value={tab} onChange={(t: Tab) => setSp({ t }, { replace: true })} items={[{ value: 'classes', label: 'Тізім' }, { value: 'reports', label: 'Қорытындылар' }, { value: 'home', label: 'Үй тапсырмасы' }]} />
              {tab === 'classes' && <Classes list={classes} reload={load} onPrint={setPrint} />}
              {tab === 'reports' && <Reports list={reports} cname={cname} reload={load} />}
              {tab === 'home' && <Homeworks {...hw} cname={cname} classes={classes} reload={load} />}
            </>}
        </main>
        <Footer />
      </div>
      {print && <div className="cards-print">{print.map((s) => <PaperCard key={s.n} s={s} />)}</div>}
    </>
  );
}

/* ───────── сыныптар ───────── */
function Classes({ list, reload, onPrint }: { list: ClassRow[]; reload: () => Promise<void>; onPrint: (s: Student[]) => void }) {
  const [edit, setEdit] = useState<ClassRow | 'new' | null>(null);
  const nums = Array.from({ length: 30 }, (_, i) => ({ n: i + 1, name: '' }));
  if (edit) return <Editor c={edit === 'new' ? null : edit} onDone={async (ch) => { setEdit(null); if (ch) await reload(); }} />;
  return (
    <section className="sch__sec">
      <div className="sch__grid">
        {list.map((c) => (
          <article key={c.id} className="sch__card">
            <h2>{c.name}</h2><p className="t-muted">{`${c.students.length} оқушы`}</p>
            <div className="sch__btns"><button type="button" className="btn btn--primary" disabled={!c.students.length} onClick={() => onPrint(c.students)}>Карточкаларын басып шығару</button><button type="button" className="btn" onClick={() => setEdit(c)}>Өзгерту</button></div>
          </article>
        ))}
        <button type="button" className="sch__add" onClick={() => setEdit('new')}><b>+</b>Сынып қосу</button>
      </div>
      <div className="sch__help">
        <div><h2 className="t-headline">Қағаз карточкалар қалай жұмыс істейді?</h2>
          <ol>
            <li>Әр оқушыға өз нөмірі бар карточка беріледі. Ол жыл бойы қолданылады.</li>
            <li>Сұрақ шыққанда оқушы карточканы жауабы (A, B, C немесе D) жоғары тұратындай етіп көтереді.</li>
            <li>Сіз пульт болып тұрған телефонда «Карточкаларды санау» батырмасын басып, камераны сынып бойымен жүргізесіз.</li>
          </ol>
          <button type="button" className="link" onClick={() => onPrint(nums)}>Аты жазылмаған 30 карточка басып шығару</button></div>
        <div className="sch__demo"><PaperCard s={{ n: 7, name: 'Айгүл С.' }} /></div>
      </div>
    </section>
  );
}
function Editor({ c, onDone }: { c: ClassRow | null; onDone: (changed: boolean) => void }) {
  const [name, setName] = useState(c?.name || ''), [grade, setGrade] = useState<number>(c?.grade || 5);
  const [text, setText] = useState(''), [rows, setRows] = useState<Student[]>(c?.students || []);
  const [err, setErr] = useState(''), [busy, setBusy] = useState(false);
  /** Өрісте тұрған есімдерді тізімге қосу; «Сақтау» бірден басылса да, жазылғаны жоғалмайды */
  const merge = () => {
    const free = (a: Student[]) => { for (let n = 1; n <= MAX_CARDS; n++) if (!a.some((x) => x.n === n)) return n; return 0; };
    const next = [...rows]; let cut = 0;
    text.split('\n').map(shortName).filter(Boolean).forEach((nm) => { const n = free(next); if (n) next.push({ n, name: nm }); else cut++; });
    next.sort((a, b) => a.n - b.n); setRows(next); setText(''); setErr(cut ? `Бір сыныпта ең көбі ${MAX_CARDS} оқушы: ${cut} есім қосылмады.` : '');
    return { next, cut };
  };
  const save = async () => {
    const m = text.trim() ? merge() : { next: rows, cut: 0 }; if (m.cut) return; // сыймаған есімдерді алдымен мұғалім көрсін
    const s = m.next.map((r) => ({ n: r.n, name: r.name.trim() })).filter((r) => r.name);
    if (!name.trim()) { setErr('Сыныптың атауын жазыңыз, мысалы 8А.'); return; }
    setBusy(true); try { await saveClass({ id: c?.id, name: name.trim(), grade, students: s }); onDone(true); } catch { setErr('Сақталмады. Интернетті тексеріңіз.'); setBusy(false); }
  };
  const del = async () => { if (!c || !confirm(`${c.name} сыныбының тізімі өшірілсін бе? Сабақ қорытындылары бөлек сақталады, оларды «Қорытындылар» бөлімінен өшіресіз.`)) return; setBusy(true); try { await deleteClass(c.id); onDone(true); } catch { setErr('Өшірілмеді.'); setBusy(false); } };
  return (
    <section className="sch__sec sch__edit">
      <div className="sch__two"><label className="field"><span>Сыныптың атауы</span><input className="input" maxLength={20} value={name} onChange={(e) => setName(e.target.value)} placeholder="5А" /></label>
        <label className="field"><span>Параллель</span><select className="input" value={grade} onChange={(e) => setGrade(+e.target.value)}>{GRADES.map((g) => <option key={g} value={g}>{`${g}-сынып`}</option>)}</select></label></div>
      <label className="field"><span>Оқушылар: журналдан көшіріп қойыңыз, әр жолда бір оқушы (Тегі Аты)</span><textarea className="input" rows={5} value={text} onChange={(e) => setText(e.target.value)} placeholder="Серікова Айгүл
Омаров Дамир" /></label>
      <div className="sch__btns"><button type="button" className="btn" disabled={!text.trim()} onClick={merge}>Тізімге қосу</button></div>
      <p className="t-small">Тек аты мен тегінің бірінші әрпі сақталады: «Айгүл С.». Нөмір — оқушының карточка нөмірі.</p>
      {rows.length > 0 && <ol className="sch__names">{rows.map((r) => <li key={r.n}><i>{r.n}</i><input className="input" maxLength={30} aria-label={`№${r.n}`} value={r.name} onChange={(e) => setRows(rows.map((x) => (x.n === r.n ? { ...x, name: e.target.value } : x)))} /><button type="button" aria-label={`${r.name}: өшіру`} onClick={() => setRows(rows.filter((x) => x.n !== r.n))}>×</button></li>)}</ol>}
      {err && <p className="sch__err" role="alert">{err}</p>}
      <div className="sch__btns"><button type="button" className="btn btn--primary" disabled={busy} onClick={save}>Сақтау</button><button type="button" className="btn" onClick={() => onDone(false)}>Болдырмау</button>{c && <button type="button" className="btn btn--danger" disabled={busy} onClick={del}>Сыныпты өшіру</button>}</div>
    </section>
  );
}
/** Бір карточка: A4 парағына екеуі сыяды. Әр әріп өз жағы жоғары тұрғанда оқылады */
export function PaperCard({ s }: { s: Student }) {
  const g = grid(s.n), N = g.length;
  return (
    <div className="pcard">
      <div className="pcard__in">
        {(['A', 'B', 'C', 'D'] as const).map((l) => <b key={l} className={`pcard__l pcard__l--${l}`}>{l}</b>)}
        <svg viewBox={`0 0 ${N} ${N}`} shapeRendering="crispEdges" aria-hidden>{g.flatMap((r, y) => r.map((b, x) => b && <rect key={`${x}-${y}`} x={x} y={y} width="1" height="1" />))}</svg>
      </div>
      <p><b>№{s.n}</b> {s.name}</p>
    </div>
  );
}

/* ───────── сабақ қорытындылары ───────── */
function Reports({ list, cname, reload }: { list: ReportRow[]; cname: (id: string | null) => string; reload: () => Promise<void> }) {
  const [cls, setCls] = useState('all'), [open, setOpen] = useState<string | null>(null);
  const ids = [...new Set(list.map((r) => r.class_id || ''))];
  const rows = list.filter((r) => cls === 'all' || (r.class_id || '') === cls);
  const del = async (r: ReportRow) => { if (!confirm('Бұл қорытынды өшірілсін бе?')) return; try { await deleteReport(r.id); await reload(); } catch { alert('Өшірілмеді.'); } };
  if (!list.length) return <p className="sch__empty">Әзірге қорытынды жоқ. Тақтада «Сабақты бастау» батырмасын басып, сабақ соңында «Сабақты аяқтау» таңдасаңыз, нәтиже осында шығады. <Link to="/app">Сабақ таңдау</Link></p>;
  return (
    <section className="sch__sec">
      {ids.length > 1 && <select className="input sch__sel" aria-label="Сынып" value={cls} onChange={(e) => setCls(e.target.value)}><option value="all">Барлық сынып</option>{ids.map((i) => <option key={i} value={i}>{cname(i || null)}</option>)}</select>}
      {rows.map((r) => {
        const d = r.data, ks = d.questions.map((_, i) => share(d, i)).filter((x): x is number => x !== null), avg = ks.length ? ks.reduce((a, b) => a + b, 0) / ks.length : null, w = weak(d);
        return (
          <article key={r.id} className={`sch__row${open === r.id ? ' is-open' : ''}`}>
            <button type="button" className="sch__head" aria-expanded={open === r.id} onClick={() => setOpen(open === r.id ? null : r.id)}><span><small>{day(r.ended_at)} · {cname(r.class_id)}</small><b>{r.topic}</b></span><em className="tabular">{pct(avg)}</em></button>
            {open === r.id && <div className="sch__body">
              {!d.questions.length ? <p className="t-muted">Бұл сабақта жауап жиналмаған.</p> : <>
                {w.length > 0 && <><h3>Қайталау керек</h3><ul>{w.map((x) => <li key={x.i}><b>{pct(x.k)}</b> {clean(x.q.text)}</li>)}</ul></>}
                <div className="sch__tbl"><table><thead><tr><th>Оқушы</th>{d.questions.map((q, i) => <th key={i} title={clean(q.text)}>{i + 1}</th>)}<th>Дұрыс</th></tr></thead>
                  <tbody>{d.people.map((p, k) => <tr key={k}><th scope="row">{p.name}</th>{p.a.map((a, i) => <td key={i} className={a === 1 ? 'ok' : a === 0 ? 'no' : ''} title={a === 0 ? p.w?.[i] : undefined}>{a === 1 ? '✓' : a === 0 ? '✗' : '·'}</td>)}<td className="tabular">{p.a.some((x) => x !== null) ? `${p.a.filter(Boolean).length} / ${p.a.filter((x) => x !== null).length}` : '—'}</td></tr>)}</tbody>
                  <tfoot><tr><th>Сынып</th>{d.questions.map((_, i) => <td key={i}>{pct(share(d, i))}</td>)}<td /></tr></tfoot></table></div>
                <h3>Сұрақтар</h3><ol>{d.questions.map((q, i) => <li key={i}>{clean(q.text)} <b>{clean(q.correct)}</b></li>)}</ol>
                {d.teams && <p>{d.teams.map((t) => `${t.name}: ${t.score}`).join(' · ')}</p>}
              </>}
              {d.stages && d.stages.length > 0 && <p className="t-small">Уақыт (жоспар → нақты, мин): {d.stages.map((s) => `${s.s} ${s.plan} → ${s.real}`).join(' · ')}</p>}
              <div className="sch__btns"><Link className="btn" to={board(r.v, r.n)}>Сабақты ашу</Link><button type="button" className="btn btn--danger" onClick={() => del(r)}>Өшіру</button></div>
            </div>}
          </article>
        );
      })}
    </section>
  );
}

/* ───────── үй тапсырмалары ───────── */
function Homeworks({ list, answers, cname, classes, reload }: { list: HwRow[]; answers: HwAnswer[]; cname: (id: string | null) => string; classes: ClassRow[]; reload: () => Promise<void> }) {
  const [open, setOpen] = useState<string | null>(null), [ok, setOk] = useState('');
  if (!list.length) return <p className="sch__empty">Әзірге тапсырма жоқ. Тақтада «Сабақ жолы» бөлімінің соңғы кезеңінен «Үй тапсырмасын сілтемемен беру» батырмасын басыңыз. <Link to="/app">Сабақ таңдау</Link></p>;
  const copy = async (h: HwRow) => { try { await navigator.clipboard.writeText(hwUrl(h.code)); setOk(h.id); setTimeout(() => setOk(''), 2000); } catch { /* */ } };
  const run = async (q: string, f: () => Promise<void>) => { if (!confirm(q)) return; try { await f(); await reload(); } catch { alert('Өшірілмеді.'); } };
  return (
    <section className="sch__sec">
      {list.map((h) => {
        const a = answers.filter((x) => x.homework_id === h.id), n = classes.find((c) => c.id === h.class_id)?.students.length;
        const miss = h.questions.map((q, i) => ({ q, i, k: a.length ? a.filter((x) => x.answers[i] === q.correct).length / a.length : 1 })).filter((x) => x.k < 0.6).sort((x, y) => x.k - y.k);
        return (
          <article key={h.id} className={`sch__row${open === h.id ? ' is-open' : ''}`}>
            <button type="button" className="sch__head" aria-expanded={open === h.id} onClick={() => setOpen(open === h.id ? null : h.id)}><span><small>мерзімі {h.due.slice(0, 10).split('-').reverse().join('.')} · {cname(h.class_id)} · {courseShort(h.v)}</small><b>{h.title}</b></span><em className="tabular">{a.length}{n ? ` / ${n}` : ''} тапсырды</em></button>
            {open === h.id && <div className="sch__body">
              {a.length > 0 ? <div className="sch__tbl"><table><thead><tr><th>Оқушы</th>{h.questions.map((q, i) => <th key={i} title={q.text}>{i + 1}</th>)}<th>Дұрыс</th><th /></tr></thead><tbody>{a.map((x) => <tr key={x.id}><th scope="row">{x.name}</th>{h.questions.map((q, i) => { const r = x.answers[i] === q.correct; return <td key={i} className={r ? 'ok' : 'no'} title={r ? undefined : x.answers[i]}>{r ? '✓' : '✗'}</td>; })}<td className="tabular">{x.score} / {x.total}</td><td><button type="button" className="link" onClick={() => run(`${x.name}: жұмысы өшірілсін бе? Содан кейін қайта тапсыра алады.`, () => deleteHwAnswer(x.id))}>Өшіру</button></td></tr>)}</tbody></table></div> : <p className="t-muted">Әлі ешкім тапсырған жоқ.</p>}
              {miss.length > 0 && <><h3>Көп қате кеткен сұрақтар</h3><ul>{miss.map((x) => <li key={x.i}><b>{pct(x.k)}</b> {x.q.text}</li>)}</ul></>}
              <div className="sch__btns"><button type="button" className="btn btn--primary" onClick={() => copy(h)}>{ok === h.id ? 'Көшірілді' : 'Сілтемені көшіру'}</button><button type="button" className="btn btn--danger" onClick={() => run('Тапсырма мен оқушылардың жауаптары өшірілсін бе?', () => deleteHomework(h.id))}>Өшіру</button></div>
            </div>}
          </article>
        );
      })}
    </section>
  );
}
