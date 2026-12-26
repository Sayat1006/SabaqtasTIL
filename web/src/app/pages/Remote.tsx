import { useCallback, useEffect, useRef, useState } from 'react';
import { Mark } from '../ui/icons';
import { useRemotePhone, type Cmd, type RemoteState } from '../lib/remote';
import { detect } from '../lib/markers';
import './school.css';

/** /r — мұғалімнің телефоны: слайдты ауыстыру, жазбалар мен жауаптар, қағаз карточкаларды камерамен санау */
export default function Remote() {
  const { status, st, seen, send } = useRemotePhone();
  const [scan, setScan] = useState(false);
  const [, tick] = useState(0);
  useEffect(() => { document.title = 'Пульт · SABAQTAS'; }, []);
  // экран сөнбесін
  useEffect(() => {
    let lock: { release: () => Promise<void> } | null = null, off = false;
    const get = async () => { try { const w = await (navigator as unknown as { wakeLock?: { request: (t: string) => Promise<{ release: () => Promise<void> }> } }).wakeLock?.request('screen'); if (off) void w?.release(); else lock = w || null; } catch { /* */ } };
    const v = () => { if (!document.hidden) void get(); };
    void get(); document.addEventListener('visibilitychange', v);
    return () => { off = true; document.removeEventListener('visibilitychange', v); void lock?.release().catch(() => {}); };
  }, []);
  // тақта жауап беріп тұр ма: 10 секунд сайын сұраймыз
  useEffect(() => { const t = setInterval(() => { if (!document.hidden) { send({ c: 'hi' }); tick((x) => x + 1); } }, 10000); return () => clearInterval(t); }, [send]);
  useEffect(() => { if (!st?.show || st.show.reveal) setScan(false); }, [st?.show?.id, st?.show?.reveal]); // eslint-disable-line react-hooks/exhaustive-deps

  if (status !== 'on' || !st) return (
    <div className="join"><header className="join__top"><Mark /><span>SABAQTAS</span></header><main className="join__main"><div className="join__card join__wait">
      {status === 'pair' ? <><div className="join__spin" /><p>Тақтаға қосылып жатыр…</p></> : <>
        <h2>{status === 'taken' ? 'Бұл код жарамсыз' : status === 'bye' ? 'Тақта ажыратылды' : 'Мұғалімнің пульті'}</h2>
        <p className="t-muted">Тақтаның төменгі жолағынан «Тағы» → «Телефонды пульт ету» таңдап, жаңа кодты түсіріңіз.</p></>}
    </div></main></div>
  );
  const lost = Date.now() - seen > 25000;
  if (scan && st.show) return <Scanner st={st} send={send} onClose={() => setScan(false)} />;
  return <Pult st={st} send={send} lost={lost} onScan={() => setScan(true)} />;
}

function Pult({ st, send, lost, onScan }: { st: RemoteState; send: (c: Cmd) => void; lost: boolean; onScan: () => void }) {
  const [timer, setTimer] = useState(false);
  const tap = (c: Cmd) => { navigator.vibrate?.(15); send(c); };
  const s = st.show;
  return (
    <div className="rc">
      <header className="rc__top">
        <div><small>{st.grade} сынып · слайд {st.i + 1} / {st.n}</small><b>{st.topic}</b></div>
        {st.stage && st.run && <span className={st.stage.late ? 'late' : ''}><small>{st.stage.name}</small><b>{st.stage.late ? `${st.stage.late} мин кеш` : `${Math.max(0, st.stage.left)} мин`}</b></span>}
      </header>
      {lost && <p className="rc__lost">Тақтамен байланыс үзілді. Интернетті тексеріңіз.</p>}
      <main className="rc__main">
        {s ? (
          <section className="rc__show">
            <small>Сұрақ {s.at + 1} / {s.of} · жауап берді {s.answered}{s.total > 0 && ` / ${s.total}`}</small>
            <h1>{s.text}</h1>
            <ul>{s.options.map((o, k) => <li key={k} className={o === s.correct ? 'ok' : ''}><b>{'ABCDEF'[k]}</b>{o}</li>)}</ul>
            {!s.options.length && s.correct && <p className="rc__ans">{s.correct}</p>}
          </section>
        ) : (<>
          <section><small>Тақтада{st.max > 0 && ` · ${st.step} / ${st.max}`}</small><h1>{st.title || st.topic}</h1>
            {st.next && <p className="rc__next">Келесі: {st.next}</p>}</section>
          {st.answer && <section className="rc__ans"><small>Дұрыс жауап</small><p>{st.answer}</p></section>}
          {st.notes && <section><small>Жазба</small><p className="rc__notes">{st.notes}</p></section>}
          {st.stage && st.stage.notes.length > 0 && <section><small>ҚМЖ бойынша: {st.stage.name}</small>{st.stage.notes.map((x, i) => <p key={i}>{x}</p>)}</section>}
        </>)}
      </main>
      <footer className="rc__foot">
        {s ? (<>
          {!s.reveal && s.options.length > 0 && <button type="button" className="rc__scan" onClick={onScan}>Карточкаларды санау{s.got.length > 0 && ` · ${s.got.length}`}</button>}
          <div className="rc__row"><button type="button" onClick={() => tap({ c: 'close' })}>Жабу</button><button type="button" className="rc__go" onClick={() => tap({ c: 'show' })}>{!s.reveal ? 'Жауапты көрсету' : s.at < s.of - 1 ? 'Келесі сұрақ' : 'Аяқтау'}</button></div>
        </>) : (<>
          {timer ? <div className="rc__tools">{[1, 2, 3, 5].map((m) => <button key={m} type="button" onClick={() => { tap({ c: 'timer', s: m * 60 }); setTimer(false); }}>{m} мин</button>)}<button type="button" onClick={() => { tap({ c: 'timer', s: 0 }); setTimer(false); }}>Тоқтату</button></div>
            : <div className="rc__tools">
              <button type="button" onClick={() => setTimer(true)}>Таймер</button>
              <button type="button" aria-pressed={st.dark} onClick={() => tap({ c: 'dark' })}>{st.dark ? 'Экранды ашу' : 'Экранды жабу'}</button>
              {st.canAsk && <button type="button" className="rc__ask" onClick={() => tap({ c: 'ask' })}>Сыныптан сұрау</button>}
            </div>}
          <div className="rc__row"><button type="button" onClick={() => tap({ c: 'go', d: -1 })}>Артқа</button><button type="button" className="rc__go" onClick={() => tap({ c: 'go', d: 1 })}>Әрі қарай</button></div>
        </>)}
      </footer>
    </div>
  );
}

/** Сыныпты камерамен жүргізіп шыққанда карточкалар танылады. Екі кадр қатарынан бірдей көрінсе ғана қабылданады */
function Scanner({ st, send, onClose }: { st: RemoteState; send: (c: Cmd) => void; onClose: () => void }) {
  const video = useRef<HTMLVideoElement>(null), over = useRef<HTMLCanvasElement>(null);
  const [got, setGot] = useState<Record<number, string>>({});
  const gotR = useRef(got);
  const [err, setErr] = useState('');
  const qid = st.show!.id, list = st.students;
  const add = useCallback((a: [number, string][]) => { gotR.current = { ...gotR.current, ...Object.fromEntries(a) }; setGot(gotR.current); navigator.vibrate?.(25); send({ c: 'cards', q: qid, a }); }, [qid, send]);
  useEffect(() => {
    let off = false, stream: MediaStream | null = null, timer = 0, prev = new Map<number, string>();
    const cv = document.createElement('canvas'), cx = cv.getContext('2d', { willReadFrequently: true })!;
    const known = new Set(list.map((s) => s.n));
    const loop = () => {
      if (off) return;
      const v = video.current;
      if (v && v.videoWidth) {
        const W = (cv.width = v.videoWidth), H = (cv.height = v.videoHeight);
        cx.drawImage(v, 0, 0);
        const hits = detect(cx.getImageData(0, 0, W, H).data, W, H).filter((h) => !known.size || known.has(h.num));
        const fresh = hits.filter((h) => prev.get(h.num) === h.letter && gotR.current[h.num] !== h.letter).map((h) => [h.num, h.letter] as [number, string]);
        prev = new Map(hits.map((h) => [h.num, h.letter]));
        if (fresh.length) add(fresh);
        const o = over.current, g = o?.getContext('2d');
        if (o && g) {
          o.width = W; o.height = H; g.lineWidth = Math.max(4, W / 320); g.font = `700 ${Math.round(W / 40)}px system-ui`;
          hits.forEach((h) => { g.strokeStyle = g.fillStyle = '#30d158'; g.beginPath(); h.pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.stroke(); g.fillText(`${h.num} ${h.letter}`, Math.min(...h.pts.map((p) => p[0])), Math.min(...h.pts.map((p) => p[1])) - 8); });
        }
      }
      timer = window.setTimeout(loop, 60);
    };
    navigator.mediaDevices?.getUserMedia({ video: { facingMode: 'environment', width: { ideal: 1920 }, height: { ideal: 1080 } }, audio: false })
      .then((s) => { if (off) { s.getTracks().forEach((t) => t.stop()); return; } stream = s; const v = video.current!; v.srcObject = s; void v.play(); loop(); })
      .catch(() => setErr('Камера ашылмады. Браузерге камераны қолдануға рұқсат беріңіз.'));
    if (!navigator.mediaDevices) setErr('Бұл браузерде камера жұмыс істемейді.');
    return () => { off = true; clearTimeout(timer); stream?.getTracks().forEach((t) => t.stop()); };
  }, [add]); // eslint-disable-line react-hooks/exhaustive-deps
  const n = Object.keys(got).length, miss = list.filter((s) => !(s.n in got));
  return (
    <div className="scan">
      <video ref={video} playsInline muted /><canvas ref={over} />
      {err && <p className="scan__err">{err}</p>}
      <div className="scan__foot">
        <p><b>{n}</b>{list.length > 0 && ` / ${list.length}`} карточка саналды</p>
        {n > 0 && miss.length > 0 && miss.length <= 12 && <small>Қалғаны: {miss.map((s) => s.name).join(', ')}</small>}
        {n === 0 && !err && <small>Камераны сынып бойымен баяу жүргізіңіз.</small>}
        <div className="rc__row"><button type="button" onClick={onClose}>Дайын</button><button type="button" className="rc__go" onClick={() => send({ c: 'show' })}>Жауапты көрсету</button></div>
      </div>
    </div>
  );
}
