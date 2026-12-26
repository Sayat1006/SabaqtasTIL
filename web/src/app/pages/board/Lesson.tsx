import { useEffect, useMemo, useState, type ReactNode } from 'react';
import type { DeckData } from '../../deck/types';
import { TEAM_COLORS, answerOf, fastest, share, slideName, weak, type ReportData } from '../../lib/lesson';
import { isCorrect, quizOf, fromSlide, type SlideQ } from '../../lib/question';
import { IcClose } from '../../ui/icons';
import type { LessonCtl, Mode, SiteTools } from './useLesson';
import './lesson.css';

/* Сабақ өткізу режимінің тақтадағы көріністері: жол, бастау, сұрақ, командалар, қорытынды */

const mins = (m: number) => { const a = Math.max(0, Math.ceil(m)); return `${a} мин`; };
const clean = (s: string) => s.replace(/\*\*/g, '');
/** Презентациядағы нұсқалы сұрақтар (poll) */
export const pollsOf = (deck: DeckData | null): SlideQ[] => (deck?.slides || []).filter((s) => s.t === 'poll').flatMap((s) => fromSlide(s));

/* ───────── жоғарғы жіңішке жолақ + қалған уақыт ───────── */
const stageLeft = (c: LessonCtl) => (c.min >= c.run!.dur ? 'Уақыт бітті' : c.left > 0 ? mins(c.left) : `${c.late} мин кеш`);

/** Жоғарғы жолақтағы батырма: қазіргі кезең мен қалған уақыт, басса — сабақ жолы ашылады */
export function StageBtn({ c, open, onClick }: { c: LessonCtl; open: boolean; onClick: () => void }) {
  const w = c.way[c.stage];
  return (
    <button type="button" className={`ls-stage${c.late ? ' ls-stage--late' : ''}`} aria-expanded={open} onClick={onClick} title="Сабақ жолы">
      {w ? <><b>{w.s}</b><span className="tabular">{stageLeft(c)}</span></> : <b>Сабақ жолы</b>}
    </button>
  );
}

/** Панельдер жасырынғанда ғана: төменгі бұрыштағы шағын белгі */
export function PathBar({ c, onOpen, hidden }: { c: LessonCtl; onOpen: () => void; hidden: boolean }) {
  if (!c.run || !c.way.length) return null;
  const w = c.way[c.stage];
  return (
    <>
      <div className="ls-bar" aria-hidden>
        {c.way.map((x, i) => <span key={i} className={i === c.stage ? 'on' : ''} style={{ flexGrow: Math.max(0.5, x.to - x.from) }}><i style={{ width: `${Math.max(0, Math.min(1, (c.min - x.from) / (x.to - x.from))) * 100}%` }} /></span>)}
      </div>
      {!hidden && <button type="button" className={`ls-chip${c.late ? ' ls-chip--late' : ''}`} onClick={onOpen} aria-label="Сабақ жолы">
        <b>{w.s}</b><span className="tabular">{stageLeft(c)}</span>
      </button>}
    </>
  );
}

/* ───────── сабақ жолы (сол жақ панель) ───────── */
/** Ойын мен жарысқа лайық кезең: есеп шығару, жаттығу; табылмаса екінші кезең */
export const workOf = (way: { s: string }[]) => Math.max(1, way.findIndex((w) => /практика|есеп|задач|топтық|жарыс|джигсо/i.test(w.s)));
export function PathPanel({ open, onClose, c, deck, slide, site, skip, onSkip, onSlide, onAct }: {
  open: boolean; onClose: () => void; c: LessonCtl; deck: DeckData | null; slide: number; site?: SiteTools; skip: number | null; onSkip: (i: number) => void; onSlide: (i: number) => void;
  onAct: (a: 'start' | 'warm' | 'join' | 'game' | 'quiz' | 'home' | 'remote' | 'end') => void;
}) {
  const last = c.way.length - 1;
  const work = workOf(c.way);
  const acts = (i: number): [string, () => void, boolean?][] => [
    ...(i === 0 && site?.warm.length ? [[`Өткенді еске түсіру: ${site.warm.length} сұрақ`, () => onAct('warm')] as [string, () => void]] : []),
    ...(i === 0 && site?.online ? [['Оқушылардың телефонын қосу', () => onAct('join')] as [string, () => void]] : []),
    ...(i === work && i !== last && (deck?.quiz?.length || pollsOf(deck).length) ? [['Командалық жарыс', () => onAct('game')] as [string, () => void]] : []),
    ...(i === last && deck?.quiz?.length ? [[`Қорытынды тест: ${deck.quiz.length} сұрақ`, () => onAct('quiz')] as [string, () => void]] : []),
    ...(i === last && site?.online ? [['Үй тапсырмасын сілтемемен беру', () => onAct('home')] as [string, () => void]] : []),
  ];
  return (
    <aside className={`ls-path${open ? ' ls-path--open' : ''}`} aria-label="Сабақ жолы" aria-hidden={!open} inert={!open}>
      <div className="bd-live__head"><b>Сабақ жолы</b><button className="bd-x" type="button" onClick={onClose} aria-label="Жабу"><IcClose /></button></div>
      {!c.run ? <button type="button" className="bd-pill ls-go" onClick={() => onAct('start')}>Сабақты бастау</button> : (
        <div className="ls-time"><b className="tabular">{Math.floor(c.min)}</b><span>/ {c.run.dur} мин</span>
          {c.late > 0 ? <em className="late">{`жоспардан ${c.late} мин кеш`}</em> : c.stage > c.plan ? <em>жоспардан ерте</em> : <em>жоспар бойынша</em>}</div>
      )}
      {c.run && c.late > 0 && skip !== null && (
        <div className="ls-tip"><p>Уақыт үнемдеу үшін мына слайдты өткізіп жіберуге болады: <b>{skip + 1}. {slideName(deck?.slides[skip])}</b></p>
          <button type="button" onClick={() => onSkip(skip)}>Өткізу</button></div>
      )}
      <ol className="ls-stages">
        {c.way.map((w, i) => {
          const on = i === c.stage;
          return (
            <li key={i} className={`${on ? 'on' : ''}${i < c.stage ? ' done' : ''}`}>
              <button type="button" disabled={!w.f} onClick={() => onSlide(w.f - 1)}><i>{i + 1}</i><span><b>{w.s}</b><small>{Math.round(w.from)}–{Math.round(w.to)} мин{w.f ? ` · ${'слайд'} ${w.f}–${w.l}` : ''}</small></span></button>
              {on && deck && w.f > 0 && <div className="ls-slides">{deck.slides.slice(w.f - 1, w.l).map((s, k) => { const n = w.f - 1 + k; return <button key={n} type="button" aria-current={n === slide} title={slideName(s)} onClick={() => onSlide(n)}>{n + 1}</button>; })}</div>}
              {acts(i).map(([t, f]) => <button key={t} type="button" className="ls-act" onClick={f}>{t}</button>)}
            </li>
          );
        })}
      </ol>
      {!c.way.length && <p className="bd-live__muted">Бұл сабақтың кезеңдері жоқ.</p>}
      <div className="ls-foot">
        {site?.online && <button type="button" onClick={() => onAct('remote')}>{site.remote.on ? 'Пульт қосулы' : 'Телефонды пульт ету'}</button>}
        {c.run && <button type="button" className="ls-end" onClick={() => onAct('end')}>Сабақты аяқтау</button>}
      </div>
    </aside>
  );
}

/* ───────── толық экранды терезе ───────── */
export function Full({ title, sub, onClose, children }: { title: string; sub?: string; onClose?: () => void; children: ReactNode }) {
  useEffect(() => { if (!onClose) return; const k = (e: KeyboardEvent) => { if (e.key === 'Escape') { e.stopPropagation(); onClose(); } }; addEventListener('keydown', k, true); return () => removeEventListener('keydown', k, true); }, [onClose]);
  return (
    <div className="ls-full" role="dialog" aria-modal aria-label={title}>
      <div className="ls-card">
        <header><div><h2>{title}</h2>{sub && <p>{sub}</p>}</div>{onClose && <button className="bd-x" type="button" onClick={onClose} aria-label="Жабу"><IcClose /></button>}</header>
        {children}
      </div>
    </div>
  );
}
function Pick<T extends string | number>({ value, onChange, items }: { value: T; onChange: (v: T) => void; items: { v: T; t: string; d?: string }[] }) {
  return <div className="ls-pick" role="group">{items.map((x) => <button key={String(x.v)} type="button" aria-pressed={x.v === value} onClick={() => onChange(x.v)}><b>{x.t}</b>{x.d && <small>{x.d}</small>}</button>)}</div>;
}

/* ───────── сабақты бастау ───────── */
export function StartCard({ topic, grade, site, onStart, onClose }: { topic: string; grade: number; site?: SiteTools; onStart: (o: { dur: number; classId: string | null; mode: Mode }) => void; onClose: () => void }) {
  const get = (k: string, d: string) => { try { return localStorage.getItem(k) || d; } catch { return d; } };
  const cls = (site?.classes || []).filter((x) => !x.grade || x.grade === grade);
  const [dur, setDur] = useState(() => +get('fs-ls-dur', '45') || 45);
  const [mode, setMode] = useState<Mode>(() => (site?.online ? (get('fs-ls-mode', 'hand') as Mode) : 'hand'));
  const [c, setC] = useState<string>(() => { const x = get('fs-ls-cls-' + grade, ''); return cls.some((y) => y.id === x) ? x : cls.length === 1 ? cls[0].id : ''; });
  const go = () => { try { localStorage.setItem('fs-ls-dur', String(dur)); localStorage.setItem('fs-ls-mode', mode); localStorage.setItem('fs-ls-cls-' + grade, c); } catch { /* */ } onStart({ dur, mode, classId: c || null }); };
  return (
    <Full title="Сабақты бастау" sub={topic} onClose={onClose}>
      {cls.length > 0 && <><h3>Сынып</h3><Pick value={c} onChange={setC} items={[...cls.map((x) => ({ v: x.id, t: x.name, d: `${x.students.length} оқушы` })), { v: '', t: 'Тізімсіз' }]} /></>}
      {site?.online && <><h3>Оқушылар сұраққа қалай жауап береді?</h3>
        <Pick<Mode> value={mode} onChange={setMode} items={[
          { v: 'phone', t: 'Телефонмен', d: 'QR-код арқылы қосылады' },
          { v: 'card', t: 'Қағаз карточкамен', d: 'Сіз телефон камерасымен санайсыз' },
          { v: 'hand', t: 'Қол көтеріп', d: 'Нәтиже жазылмайды' }]} /></>}
      <h3>Сабақтың ұзақтығы</h3>
      <Pick value={dur} onChange={setDur} items={[45, 40, 35, 30].map((v) => ({ v, t: `${v} мин` }))} />
      <div className="ls-btns"><button type="button" className="bd-pill" onClick={go}>Бастау</button></div>
    </Full>
  );
}

/* ───────── телефонды пульт ету ───────── */
export function RemotePair({ site, cards, onClose }: { site: SiteTools; cards: boolean; onClose: () => void }) {
  const r = site.remote;
  const [img, setImg] = useState('');
  useEffect(() => { if (!r.on) r.pair().catch(() => {}); return () => r.cancel(); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { if (r.url) void import('qrcode').then((m) => m.default.toDataURL(r.url, { margin: 1, width: 640 })).then(setImg); }, [r.url]);
  return (
    <Full title={r.on ? 'Телефон қосылды' : 'Телефоныңызды пульт етіңіз'} onClose={onClose}
      sub={r.on ? undefined : 'Бұл код тек мұғалімге. Бірінші қосылған телефон ғана қабылданады.'}>
      {r.on ? (<>
        <p className="ls-note">Слайдты телефоннан ауыстырасыз. Жазбалар мен дұрыс жауаптар тек телефонда көрінеді.</p>
        <div className="ls-btns"><button type="button" className="bd-pill" onClick={onClose}>Жалғастыру</button><button type="button" className="bd-pill bd-pill--ghost" onClick={() => { r.off(); setTimeout(() => void r.pair(), 300); }}>Басқа телефон қосу</button></div>
      </>) : (
        <div className="ls-qr">{img ? <img src={img} alt="QR-код" /> : <span>Дайындалуда…</span>}
          <ol><li>Телефоныңыздың камерасын кодқа бағыттаңыз.</li><li>Шыққан сілтемені ашыңыз. Кабинетке кіру керек емес.</li>{cards && <li>Карточкаларды да осы телефонмен санайсыз.</li>}</ol></div>
      )}
    </Full>
  );
}

/* ───────── сұрақ толық экранда ───────── */
export function Show({ c, mode, remoteOn }: { c: LessonCtl; mode: Mode; remoteOn: boolean }) {
  const s = c.show!, q = c.q!;
  const lq = c.live(q, true, s.reveal);
  const opts = q.options || [];
  const all = c.people.map((p) => answerOf(p, lq, c.phones, c.cards)).filter((x): x is string => x !== null);
  const total = Math.max(c.people.length, all.length), max = Math.max(1, all.length);
  const right = all.filter((a) => isCorrect(lq, a) === true).length;
  const fast = s.reveal ? fastest(lq, c.people, c.phones) : [];
  const name = { warm: 'Өткенді еске түсіру', quiz: 'Қорытынды тест', game: 'Командалық жарыс', slide: 'Сұрақ' }[s.kind] || '';
  return (
    <div className="ls-show" role="dialog" aria-label={name}>
      <header><span>{name}{s.qs.length > 1 && ` · ${s.at + 1} / ${s.qs.length}`}</span>
        {(all.length > 0 || c.people.length > 0) && <span className="ls-show__n tabular">Жауап берді: <b>{all.length}</b> / {total}</span>}
        <button className="bd-x" type="button" onClick={c.closeShow} aria-label="Жабу"><IcClose /></button></header>
      <div className="ls-show__main">
        <p className={`ls-show__q${q.text.length > 110 ? ' ls-show__q--s' : ''}`}>{clean(q.text)}</p>
        {opts.length > 0 ? (
          <div className="ls-opts">
            {opts.map((o, k) => {
              const n = all.filter((a) => a === o).length, ok = q.correct === o;
              return <div key={k} className={`ls-opt ls-opt--${k}${s.reveal ? (ok ? ' ok' : ' no') : ''}`}>{s.reveal && all.length > 0 && <i style={{ width: `${(n / max) * 100}%` }} />}<b>{'ABCDEF'[k]}</b><span>{clean(o)}</span>{s.reveal && all.length > 0 && <em className="tabular">{Math.round((n / max) * 100)}%</em>}</div>;
            })}
          </div>
        ) : s.reveal && q.correct && <p className="ls-show__ans">{clean(q.correct)}</p>}
        {s.reveal && all.length > 0 && <p className="ls-show__sum">Дұрыс жауап бергендер: <b>{Math.round((right / all.length) * 100)}%</b>{fast.length > 0 && <> · Ең жылдам: <b>{fast.join(', ')}</b></>}</p>}
        {!s.reveal && mode === 'card' && <p className="ls-show__hint">{remoteOn ? 'Карточканы жауабың жоғары тұратындай етіп көтер' : 'Карточкаларды санау үшін «Сабақ жолы» → «Телефонды пульт ету»'}</p>}
      </div>
      {c.teams && s.kind === 'game' && <TeamBar c={c} />}
      <footer>
        {s.at > 0 && <button type="button" className="bd-pill bd-pill--ghost" onClick={c.back}>Алдыңғы</button>}
        <button type="button" className="bd-pill" onClick={c.advance}>{!s.reveal ? 'Жауапты көрсету' : s.at < s.qs.length - 1 ? 'Келесі сұрақ' : 'Аяқтау'}</button>
      </footer>
    </div>
  );
}

/* ───────── командалар ───────── */
export function TeamBar({ c }: { c: LessonCtl }) {
  const top = Math.max(...c.scores);
  return (
    <div className="ls-teams">
      {c.teams!.map((t, k) => (
        <div key={k} style={{ ['--tc' as string]: TEAM_COLORS[k] }} className={top > 0 && c.scores[k] === top ? 'top' : ''}>
          <button type="button" onClick={() => c.bonus(k, -1)} aria-label={`${t.name} −1`}>−</button>
          <span><small>{t.name}</small><b className="tabular">{c.scores[k]}</b></span>
          <button type="button" onClick={() => c.bonus(k, 1)} aria-label={`${t.name} +1`}>+</button>
        </div>
      ))}
    </div>
  );
}
export function GameCard({ c, deck, onClose }: { c: LessonCtl; deck: DeckData | null; onClose: () => void }) {
  const qs = useMemo(() => {
    const used = new Set(c.asked.map((x) => x.text)), out: SlideQ[] = [];
    [...pollsOf(deck), ...quizOf(deck)].forEach((x) => { if (!used.has(x.text) && !out.some((y) => y.text === x.text)) out.push(x); });
    return out.length ? out : [...pollsOf(deck), ...quizOf(deck)];
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <Full title="Командалық жарыс" sub={`${qs.length} сұрақ. Команда ұпайы — дұрыс жауап бергендердің үлесі, сондықтан оқушы саны тең болмаса да әділ.`} onClose={onClose}>
      <h3>Неше команда?</h3>
      <Pick value={c.teams?.length || 0} onChange={(n) => c.setTeams(n)} items={[2, 3, 4].map((v) => ({ v, t: String(v) }))} />
      {c.teams && <>
        <div className="ls-roster">{c.teams.map((t, k) => <div key={k} style={{ ['--tc' as string]: TEAM_COLORS[k] }}><b>{t.name}</b>{t.ids.length ? t.ids.map((id) => <span key={id}>{c.people.find((p) => p.id === id)?.name}</span>) : <small>Қатар бойынша бөліңіз</small>}</div>)}</div>
        {!c.people.length && <p className="ls-note">Телефон да, карточка да қосылмаған: ұпайды + және − батырмаларымен өзіңіз қоясыз.</p>}
        <div className="ls-btns"><button type="button" className="bd-pill" onClick={() => { onClose(); c.openShow('game', qs); }}>Жарысты бастау</button>{c.people.length > 1 && <button type="button" className="bd-pill bd-pill--ghost" onClick={() => c.setTeams(c.teams!.length)}>Қайта араластыру</button>}</div>
      </>}
    </Full>
  );
}

/* ───────── үй тапсырмасы ───────── */
const plusDays = (d: number) => new Date(Date.now() + d * 864e5 + 5 * 3600e3).toISOString().slice(0, 10); // Қазақстан уақыты (UTC+5)
export function HomeCard({ classId, deck, site, onClose }: { classId: string | null; deck: DeckData | null; site: SiteTools; onClose: () => void }) {
  const qs = useMemo(() => { const o: SlideQ[] = []; [...quizOf(deck), ...pollsOf(deck)].forEach((x) => { if (!o.some((y) => y.text === x.text)) o.push(x); }); return o; }, [deck]);
  const [note, setNote] = useState(() => { const h = deck?.slides.find((s) => s.t === 'home') as { items?: [string, string][] } | undefined; return (h?.items || []).map(([a, b]) => clean(`${a}: ${b}`)).join('\n').slice(0, 900); });
  const [due, setDue] = useState(plusDays(3));
  const [url, setUrl] = useState(''), [img, setImg] = useState(''), [busy, setBusy] = useState(false), [err, setErr] = useState(''), [ok, setOk] = useState(false);
  const make = async () => {
    setBusy(true); setErr('');
    try { const u = await site.makeHomework({ class_id: classId, note, due, qs }); setUrl(u); setImg(await (await import('qrcode')).default.toDataURL(u, { margin: 1, width: 640 })); }
    catch { setErr('Тапсырма жасалмады. Интернетті тексеріңіз.'); }
    setBusy(false);
  };
  const copy = async () => { try { await navigator.clipboard.writeText(url); setOk(true); setTimeout(() => setOk(false), 2000); } catch { /* */ } };
  if (url) return (
    <Full title="Үй тапсырмасы дайын" sub={`Мерзімі: ${due.split('-').reverse().join('.')} (қоса алғанда)`} onClose={onClose}>
      <div className="ls-qr">{img && <img src={img} alt="QR-код" />}<div><p>Оқушылар кодты түсіріп алады немесе сілтемені сынып чатына жібересіз.</p><code>{url.replace(/^https?:\/\//, '')}</code><div className="ls-btns"><button type="button" className="bd-pill" onClick={copy}>{ok ? 'Көшірілді' : 'Сілтемені көшіру'}</button></div></div></div>
    </Full>
  );
  return (
    <Full title="Үй тапсырмасы" sub={`Осы сабақтан ${Math.min(12, qs.length)} тест сұрағы. Жүйе өзі тексереді, нәтижесі «Оқушыларым» бетінде көрінеді.`} onClose={onClose}>
      <h3>Мерзімі</h3>
      <Pick value={due} onChange={setDue} items={[[1, 'Ертең'], [3, '3 күн'], [7, '1 апта']].map(([d, t]) => ({ v: plusDays(d as number), t: String(t) }))} />
      <h3>Қосымша тапсырма (оқушыға көрінеді)</h3>
      <textarea className="ls-area" value={note} maxLength={1000} rows={4} onChange={(e) => setNote(e.target.value)} />
      {err && <p className="bd-live__err">{err}</p>}
      <div className="ls-btns"><button type="button" className="bd-pill" disabled={busy || !qs.length} onClick={make}>Сілтеме жасау</button></div>
    </Full>
  );
}

/* ───────── қорытынды: тақтада тек сынып бойынша жалпы нәтиже, жеке қателер — мұғалімнің кабинетінде ───────── */
export function Summary({ data, saved, site, onHome, onClose }: { data: ReportData; saved: boolean | null; site?: SiteTools; onHome: () => void; onClose: () => void }) {
  const ks = data.questions.map((_, i) => share(data, i)).filter((x): x is number => x !== null);
  const avg = ks.length ? Math.round(ks.reduce((a, b) => a + b, 0) / ks.length * 100) : null;
  const top = data.people.map((p) => ({ name: p.name, k: p.a.filter(Boolean).length })).filter((p) => p.k > 0).sort((a, b) => b.k - a.k).slice(0, 3);
  const w = weak(data).slice(0, 3);
  return (
    <Full title="Сабақ аяқталды" onClose={onClose}>
      {avg !== null ? <>
        <div className="ls-stats"><div><b>{avg}%</b><small>дұрыс жауап</small></div><div><b>{data.questions.length}</b><small>сұрақ</small></div><div><b>{data.people.filter((p) => p.a.some((x) => x !== null)).length}</b><small>оқушы жауап берді</small></div></div>
        {data.teams && <p className="ls-note">{data.teams.map((t) => `${t.name}: ${t.score}`).join(' · ')}</p>}
        {top.length > 0 && <p className="ls-note">Үздіктер: <b>{top.map((t) => t.name).join(', ')}</b></p>}
        {w.length > 0 && <><h3>Қайталау керек</h3><ul className="ls-weak">{w.map((x) => <li key={x.i}><b>{Math.round(x.k! * 100)}%</b>{clean(x.q.text)}</li>)}</ul></>}
      </> : <p className="ls-note">Бұл сабақта жауап жиналған жоқ. Келесі жолы оқушылардың телефонын немесе қағаз карточкаларды қосып көріңіз: кім не түсінбегені көрінеді.</p>}
      {site && saved !== null && <p className="ls-note">{saved ? 'Қорытынды «Оқушыларым» бетінде сақталды.' : 'Интернет жоқ: қорытынды осы құрылғыда тұр, интернет қосылғанда өзі жіберіледі.'}</p>}
      <div className="ls-btns">{site?.online && <button type="button" className="bd-pill" onClick={onHome}>Үй тапсырмасын беру</button>}<button type="button" className="bd-pill bd-pill--ghost" onClick={onClose}>Жабу</button></div>
    </Full>
  );
}
