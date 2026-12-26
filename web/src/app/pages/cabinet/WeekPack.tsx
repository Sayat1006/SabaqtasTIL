import { useMemo, useRef, useState } from 'react';
import { useAccount } from '../../lib/account';
import { courseShort, week } from '../../lib/config';
import { dm, fetchFile, saveBlob, type Kind, type Lesson } from '../../lib/data';
import { zip } from '../../lib/zip';
import { IcBusy, IcDone } from '../../ui/icons';
import { useToast } from '../../ui/kit';

const KINDS: Kind[] = ['kmzh', 'pres', 'ws', 'sa'];
const safe = (s: string) => s.replace(/[\\/:*?"<>|«»\s]+/g, ' ').trim().slice(0, 50).trim();

/** «Осы аптаның файлдары»: алда тұрған сабақтардың әлі жүктелмеген файлдары бір архивпен. Әр файл жүктеу шегіне әдеттегідей кіреді. */
export default function WeekPack({ lessons }: { lessons: Lesson[] }) {
  const { profile, subOf, got, markGot } = useAccount();
  const toast = useToast();
  const [at, setAt] = useState<[number, number] | null>(null);
  const stop = useRef(false);
  const w = week();
  const mine = profile?.courses || [];
  const { days, files } = useMemo(() => {
    const list = lessons.filter((l) => mine.includes(l.v) && l.date >= w.today && l.date <= w.to && subOf(l.v)).sort((a, b) => a.date.localeCompare(b.date) || a.v.localeCompare(b.v) || a.n - b.n);
    return { days: list, files: list.flatMap((l) => KINDS.filter((k) => l[k] && !got.has(`${l.v}|${l.n}|${k}`)).map((k) => ({ l, k }))) };
  }, [lessons, mine.join(), w.today, got, subOf]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!days.some((l) => KINDS.some((k) => l[k]))) return null;

  const run = async () => {
    stop.current = false;
    const out: { name: string; data: Uint8Array }[] = [], done: string[] = [];
    let err = '';
    for (let i = 0; i < files.length && !stop.current; i++) {
      const { l, k } = files[i];
      setAt([i + 1, files.length]);
      try {
        const f = await fetchFile(l.v, l.n, k);
        out.push({ name: `${dm(l.date)} ${courseShort(l.v)} №${l.disp || l.n} ${safe(l.topic)}/${f.name}`, data: new Uint8Array(await f.blob.arrayBuffer()) });
        done.push(`${l.v}|${l.n}|${k}`);
      } catch (e) { err = (e as Error).message; break; }
    }
    if (out.length) saveBlob(zip(out), `SABAQTAS_Til_${dm(w.today)}-${dm(w.to)}.zip`);
    done.forEach(markGot); setAt(null);
    if (err) toast(out.length ? `${out.length} файл архивте. Қалғаны жүктелмеді: ${err}` : err);
    else if (out.length) toast(`Дайын: ${out.length} файл бір архивте`);
  };
  const none = !files.length;
  return (
    <button className="tool" type="button" disabled={none && !at} onClick={() => { if (at) stop.current = true; else void run(); }}>
      {at ? <IcBusy className="spin" /> : none ? <IcDone /> : <IcDown />}
      <span><b>Апта файлдары</b><small role="status">{at ? `${at[0]} / ${at[1]} · ${'тоқтату'}` : none ? 'бәрі жүктелген' : `${files.length} файл, бір архив`}</small></span>
    </button>
  );
}

const IcDown = () => <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden><path d="M12 4v11M7.5 11l4.5 4.5 4.5-4.5M5 20h14" /></svg>;
