import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAccount } from '../lib/account';
import { CONFIG, COURSE, courseName, week } from '../lib/config';
import { lessonDeck, lessonPlan, loadLessons, sb, viewPages } from '../lib/data';
import { quizOf, type SlideQ } from '../lib/live';
import { useRoom } from '../lib/room';
import { useRemoteHost } from '../lib/remote';
import { createHomework, flushReports, hwQuestions, hwUrl, loadClasses, saveReport, type ClassRow } from '../lib/school';
import { useOnline } from '../lib/offline';
import { IcChevronL } from '../ui/icons';
import BoardView, { type BoardData } from './board/BoardView';
import LivePanel from './board/LivePanel';
import AiChat from './cabinet/AiChat';

/* Тақта (сайтта): сабақтың деректерін API-дан жүктеп, BoardView-ға береді. */
export default function Board() {
  const { ready, session } = useAccount();
  const qs = new URLSearchParams(location.search), V = qs.get('v') || '', N = parseInt(qs.get('n') || '', 10), grade = COURSE[V]?.grade || 5;
  const [fatal, setFatal] = useState<{ title: string; text: string; to: string; label: string } | null>(null);
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState<BoardData | null>(null);
  const [aiLesson, setAiLesson] = useState<{ v: string; n: number; topic: string; bolim?: string } | null>(null);
  const online = useOnline();
  const topic = data?.lesson.topic || '';
  const room = useRoom(topic), remote = useRemoteHost();
  const [classes, setClasses] = useState<ClassRow[]>([]);
  const [warm, setWarm] = useState<SlideQ[]>([]);
  const uid = session?.user.id;
  useEffect(() => { if (!uid) return; loadClasses().then(setClasses).catch(() => {}); void flushReports(uid); }, [uid]);
  // өткен сабақтың тесті — «Өткенді еске түсіру»
  useEffect(() => { if (!data || N < 2) return; let off = false; void lessonDeck(V, N - 1).then((d) => { if (!off) setWarm(quizOf(d).slice(0, 3)); }); return () => { off = true; }; }, [!!data]); // eslint-disable-line react-hooks/exhaustive-deps

  /* ───────── жүктеу ───────── */
  useEffect(() => {
    if (!ready) return;
    const fail = (title: string, text: string, label = 'Кабинетке') => { setFatal({ title, text, to: '/app', label }); setLoading(false); };
    if (!V || !(N > 0)) return fail('Сабақ таңдалмаған', 'Кабинеттен тақырыпты ашып, «Тақтада ашу» батырмасын басыңыз.');
    // кіргеннен кейін кабинет осы тақтаға қайта әкеледі
    if (!session) { try { sessionStorage.setItem('fs-next', location.pathname + location.search); } catch { /* */ } }
    if (!session) return fail('Кабинетке кіріңіз', 'Тақта кабинетке кірген мұғалімге ашылады.', 'Кіру');
    let off = false;
    (async () => {
      const all = await loadLessons();
      const l = all.find((x) => x.v === V && x.n === N);
      if (!l) return fail('Сабақ табылмады', 'Кабинетке оралып, тақырыпты қайта таңдаңыз.');
      const [plan, pres, ws, dk] = await Promise.all([
        lessonPlan(V, N),
        l.pres ? viewPages(V, N, 'pres').catch(() => null) : null,
        l.ws ? viewPages(V, N, 'ws').catch(() => null) : null,
        lessonDeck(V, N),
      ]);
      if (off) return;
      if (plan.status === 402) return fail('Тақта жазылыммен ашылады', `${courseName(V)}: жазылым немесе тегін сынақ мерзімі керек.`, 'Жазылымды рәсімдеу');
      if (plan.status === 401) return fail('Сессия аяқталды', 'Кабинетке қайта кіріңіз.', 'Кіру');
      const p = { pres: pres?.pages || [], ws: ws?.pages || [] };
      // интернет нашар болса да слайдтар кідірмеуі үшін бәрін алдын ала жүктеп қоямыз
      [...p.pres, ...p.ws].forEach((u) => { const i = new Image(); i.decoding = 'async'; i.src = u; });
      // анимациялы презентация болса, «Слайд» соны көрсетеді
      const deck = dk?.slides?.length ? dk : null;
      if (deck) p.pres = deck.slides.map((_, k) => `deck:${k}`);
      setData({ lesson: { grade, course: courseName(V), disp: l.disp, topic: l.topic }, pages: p, deck, stages: plan.stages || [], path: plan.path || [] });
      setAiLesson({ v: V, n: N, topic: l.topic, bolim: l.bolim });
      document.title = `${l.topic} · ${'Тақта'}`;
      setLoading(false);
      try {
        localStorage.setItem('fs-board-opened', '1');
        // әкімші есебіне: тақта ашылды (бір сабақ — күніне бір жазба)
        const k = `${session.user.id}|${week().today}|${V}|${N}`;
        if (navigator.onLine && localStorage.getItem('fs-bo') !== k) { localStorage.setItem('fs-bo', k); void sb.from('board_opens').insert({ v: V, n: N }).then(() => {}, () => {}); }
      } catch { /* */ }
      try { await (navigator as Navigator & { wakeLock?: { request: (t: string) => Promise<unknown> } }).wakeLock?.request('screen'); } catch { /* тақтаның экраны сөніп қалмасын */ }
    })().catch(() => { if (!off) navigator.onLine ? fail('Қате орын алды', 'Бетті жаңартып көріңіз.') : fail('Интернет жоқ', 'Бұл сабақ құрылғыға сақталмаған. Интернет бар кезде кабинетті бір ашып қойсаңыз, жақын сабағыңыз өзі сақталады.'); });
    return () => { off = true; };
  }, [ready, session?.access_token]); // eslint-disable-line react-hooks/exhaustive-deps

  if (fatal || loading || !data) {
    return (
      <div className="bd bd--msg">
        {loading && !fatal ? (
          <div className="bd-skel" aria-label="Сабақ жүктелуде">
            <div className="bd-skel__top"><i /><b /><em /></div>
            <div className="bd-skel__stage"><span>Сабақ жүктелуде…</span></div>
            <div className="bd-skel__tools"><i /><i /><i /></div>
          </div>
        ) : fatal && (
          <div className="bd-msg"><b>{fatal.title}</b><span>{fatal.text}</span><Link className="bd-pill" to={fatal.to}>{fatal.label}</Link></div>
        )}
      </div>
    );
  }

  return (
    <BoardView data={data} back={<Link className="bd-ib" to="/app" aria-label="Кабинетке оралу"><IcChevronL /></Link>}
      livePanel={(p) => <LivePanel {...p} room={room} />}
      site={{ v: V, n: N, classes, warm, room, remote, online, autostart: qs.get('start') === '1',
        saveReport: (r) => (uid ? saveReport(uid, { ...r, v: V, n: N, topic }) : Promise.resolve(false)),
        makeHomework: async (h) => hwUrl((await createHomework({ class_id: h.class_id, note: h.note, due: h.due, questions: hwQuestions(h.qs), v: V, n: N, title: topic })).code) }}
      aiTool={CONFIG.ai && session && online ? <AiChat uid={session.user.id} lesson={aiLesson} variant="board" /> : null}
      banner={!online && <div className="bd-offline" role="status">Интернет жоқ — сақталған нұсқа ашық. Оқушылардың телефоны қосылмайды.</div>} />
  );
}
