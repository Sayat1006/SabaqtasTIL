import { useEffect, useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAccount } from '../../lib/account';
import { CONFIG, COURSES, courseShort, week } from '../../lib/config';
import { dayPart, dm, firstName, loadLessons, type Kind, type Lesson } from '../../lib/data';
import { useToast } from '../../ui/kit';
import { AccountNav, Footer } from '../../ui/Layout';
import { AuthView, RecoverView } from '../Auth';
import Lessons, { ses } from './Lessons';
import { prepareLesson, useOnline } from '../../lib/offline';
import NextLesson from './NextLesson';
import { applyDays } from '../../lib/days';
import FirstRun from './FirstRun';
import { nextDay } from '../../lib/next';
import { ReviewAsk, TgAsk } from './Asks';
import LessonPane, { morph, useWide } from './LessonPane';
import { ClassesSheet, ProfileSheet, ReviewSheet, SubscribeSheet, TelegramSheet, ViewerSheet } from './Sheets';
import { ChatSheet, NoticePopup } from './Comms';
import AiChat from './AiChat';


/** /app — мұғалім кабинеті. Кірмеген болса — кіру/тіркелу. */
export default function Cabinet() {
  const { ready, session, recovering } = useAccount(), go = useNavigate();
  useEffect(() => { if (!session || recovering) return; try { const to = sessionStorage.getItem('fs-next'); sessionStorage.removeItem('fs-next'); if (to?.startsWith('/board?')) go(to, { replace: true }); } catch { /* */ } }, [!!session, recovering]); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <div className="shell">
      <AccountNav />
      <main className="container">
        {!ready ? <Skeleton /> : recovering ? <RecoverView /> : !session ? <AuthView /> : <Teacher />}
      </main>
      <Footer />
    </div>
  );
}

function Skeleton() {
  return (
    <div className="cab" aria-label="Жүктелуде">
      <div className="skel" style={{ width: 88, height: 88, borderRadius: 24, margin: '28px auto 12px' }} />
      <div className="skel" style={{ height: 44, maxWidth: 420, margin: '0 auto 40px' }} />
      <div className="skel" style={{ height: 44, marginBottom: 12 }} />
      <div className="skel" style={{ height: 140, marginBottom: 12 }} />
      <div className="skel" style={{ height: 140 }} />
    </div>
  );
}

type SheetId = 'subscribe' | 'classes' | 'tg' | 'profile' | 'review' | 'chat' | null;

function Teacher() {
  const { profile, subs, free, subOf } = useAccount();
  const online = useOnline();
  const toast = useToast();
  const [ktzh, setLessons] = useState<Lesson[]>([]);
  const lessons = useMemo(() => applyDays(ktzh, profile?.days), [ktzh, profile?.days]); // күндері мұғалімнің кестесімен
  const [sheet, setSheet] = useState<SheetId>(null);
  const [preset, setPreset] = useState<string | null>(null);
  const [viewing, setViewing] = useState<Lesson | null>(null);
  const wide = useWide();
  const [sel, setSel] = useState<Lesson | null>(null);
  const [picked, setPicked] = useState(''); // жоғарыда таңдалған сабақтың пәні: тізім де сол пәнге ауысады
  const [tab, setTab] = useState<Kind>('pres');
  const select = (l: Lesson | null, auto?: boolean) => { if (auto || !sel) setSel(l); else if (l && (l.v !== sel.v || l.n !== sel.n)) morph(() => setSel(l)); };
  const view = (l: Lesson) => { if (!wide) return setViewing(l); morph(() => { setSel(l); setTab('kmzh'); }); };
  useEffect(() => { loadLessons().then(setLessons); }, []);
  // Жоғарғы жолақтағы профиль мәзірінен парақша ашу
  useEffect(() => {
    const f = () => { let id: string | null = null; try { id = sessionStorage.getItem('fs-sheet'); sessionStorage.removeItem('fs-sheet'); } catch { /* */ } if (id) { setPreset(null); setSheet(id as SheetId); } };
    f(); window.addEventListener('fs-sheet', f); return () => window.removeEventListener('fs-sheet', f);
  }, []);

  // «Қате таптым»: сабақтың атауы жазылған хат
  const [draft, setDraft] = useState('');
  useEffect(() => {
    const f = (e: Event) => { const l = (e as CustomEvent<Lesson>).detail; setViewing(null); setDraft(`${courseShort(l.v)}, №${l.disp} «${l.topic}». Қате: `); setSheet('chat'); };
    window.addEventListener('fs-report', f); return () => window.removeEventListener('fs-report', f);
  }, []);

  const day = useMemo(() => nextDay(lessons, profile?.courses || [], week().today), [lessons, profile?.courses]);

  // Мектепте интернет үзілсе де ашылуы үшін: жақын күнгі сабақтардың материалы мен тақтаның коды алдын ала жүктеледі
  const dayKey = day.map((l) => `${l.v}|${l.n}`).join();
  const [kept, setKept] = useState<ReadonlySet<string>>(new Set());
  useEffect(() => {
    if (!online || !dayKey) return;
    let off = false;
    const t = setTimeout(() => {
      void import('../Board');
      void (async () => { for (const l of day) { if (off) return; if (subOf(l.v) && await prepareLesson(l) && !off) setKept((s) => new Set(s).add(`${l.v}|${l.n}`)); } })();
    }, 2500); // алдымен кабинеттің өзі ашылсын
    return () => { off = true; clearTimeout(t); };
  }, [dayKey, online]); // eslint-disable-line react-hooks/exhaustive-deps

  // Алғашқы кіру экраны: сыныптар бекітілмеген болса (осы кіргенде «кейін» десе, қайта сұрамаймыз)
  const [later, setLater] = useState(() => { try { return !!sessionStorage.getItem('fs-cls-asked'); } catch { return false; } });
  const skip = () => { setLater(true); try { sessionStorage.setItem('fs-cls-asked', '1'); } catch { /* */ } };

  // Алғашқы файлы жүктелген сәтте бір рет: «ертеңгісін Telegram-ға жіберейік пе?»
  useEffect(() => {
    if (!CONFIG.telegramBot || !profile || profile.tg_chat_id) return;
    const f = () => {
      try { if (localStorage.getItem('fs-tg-offered')) return; localStorage.setItem('fs-tg-offered', '1'); } catch { return; }
      setTimeout(() => { setViewing(null); setSheet((x) => x || 'tg'); }, 1500);
    };
    window.addEventListener('fs-downloaded', f); return () => window.removeEventListener('fs-downloaded', f);
  }, [profile?.id, profile?.tg_chat_id]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!profile) return <Skeleton />;
  const today = week().today;
  const paid = subs.filter((x) => !x.trial && x.paid_until >= today);
  const trial = subs.filter((x) => x.trial && x.paid_until >= today);
  const freeOn = !!free && !paid.length;
  const left = !freeOn && trial.length && !paid.length ? Math.max(0, Math.round((Date.parse(trial[0].paid_until) - Date.parse(today)) / 864e5)) : null;
  const name = firstName(profile.full_name);
  const lock = (g: string) => { setViewing(null); setPreset(g); setSheet('subscribe'); toast('Материалдар жазылыммен ашылады'); };
  const open = (id: SheetId) => { setPreset(null); setSheet(id); };

  if (!profile.classes_set && !later) return <div className="cab"><FirstRun name={name} onDone={skip} /></div>;
  return (
    <div className={`cab${wide ? ' cab--split' : ''}`}>
      <div className="cab__main">
      <header className="hello">
        <h1 className="t-title rise rise-1">{`Қайырлы ${dayPart()}`}{name ? `, ${name}` : ''}!</h1>
        {(left !== null || freeOn || !(profile.phone || '').trim()) && (
          <p className="hello__sub rise rise-2">
            {freeOn && free && <span>{`Тегін кезең: ${dm(free.ends)} дейін${free.courses.length === COURSES.length ? '' : `, ${free.courses.map(courseShort).join(', ')}`}${free.max_files != null ? `, ${free.max_files} файл` : ''}`}</span>}
            {left !== null && <span>{left > 0 ? `Тегін сынақ: тағы ${left} күн` : 'Тегін сынақ бүгін аяқталады'}</span>}
            {!(profile.phone || '').trim() && <button className="link" type="button" onClick={() => open('profile')}>Телефон нөмірін жазу</button>}
          </p>
        )}
      </header>

      {!online && <p className="cab__net" role="status">Интернет жоқ. Алдын ала жүктелген сабақтар ашылады.</p>}

      <NextLesson day={day} kept={kept} onLock={lock} onDays={Object.keys(profile.days || {}).length ? undefined : () => open('classes')} onPick={(l) => { ses.set(l.v); setPicked(l.v); if (wide) select(l); }} />

      <Lessons key={picked} lessons={lessons} first={day[0]?.v || ''} onView={view} onLock={lock} onClasses={() => open('classes')} sel={wide && sel ? `${sel.v}|${sel.n}` : null} onSelect={wide ? select : undefined} />

      {/* бір уақытта тек бір ұсыныс көрінеді (cabinet.css) */}
      <div className="strip strip--ask">
        <TgAsk onOpen={() => open('tg')} />
        <ReviewAsk onOpen={() => open('review')} />
      </div>

      </div>
      {wide && <LessonPane lesson={sel} onLock={lock} tab={tab} setTab={setTab} />}

      <ViewerSheet lesson={viewing} onClose={() => setViewing(null)} onLock={lock} />
      <SubscribeSheet open={sheet === 'subscribe'} onClose={() => setSheet(null)} preset={preset} />
      <ClassesSheet open={sheet === 'classes'} onClose={() => setSheet(null)} />
      <TelegramSheet open={sheet === 'tg'} onClose={() => setSheet(null)} onClasses={() => open('classes')} />
      <ProfileSheet open={sheet === 'profile'} onClose={() => setSheet(null)} />
      <ReviewSheet open={sheet === 'review'} onClose={() => setSheet(null)} />
      <ChatSheet open={sheet === 'chat'} onClose={() => { setSheet(null); setDraft(''); }} draft={draft} />
      <NoticePopup onSubscribe={() => open('subscribe')} />
      {CONFIG.ai && <AiChat uid={profile.id} lesson={wide ? sel : null} />}
    </div>
  );
}
