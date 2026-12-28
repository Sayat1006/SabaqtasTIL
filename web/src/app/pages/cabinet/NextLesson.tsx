import { useState } from 'react';
import { Link } from 'react-router-dom';
import { useAccount } from '../../lib/account';
import { courseName, courseShort, week } from '../../lib/config';
import { dm, kindLabel, type Kind, type Lesson } from '../../lib/data';
import { keyOf } from '../../lib/next';
import { swReady } from '../../lib/offline';
import { Thumb } from '../../ui/Fam';
import { IcBoard, IcDone, IcLock } from '../../ui/icons';
import { DownloadAct } from './LessonActions';

const DOW = ['дүйсенбі', 'сейсенбі', 'сәрсенбі', 'бейсенбі', 'жұма', 'сенбі', 'жексенбі'];
const dowOf = (d: string) => DOW[((Date.parse(d) / 864e5 + 3) % 7 + 7) % 7];

/** Кабинеттің басы: бүгінгі (не келесі) сабақ. Бір негізгі батырма және сол сабақтың файлдары. */
export default function NextLesson({ day, onLock, onPick, onDays, kept }: { /** интернетсіз де ашылатындар */ kept?: ReadonlySet<string>; day: Lesson[]; onLock: (course: string) => void; /** сабақ күндері әлі белгіленбеген */ onDays?: () => void; onPick?: (l: Lesson) => void }) {
  const { subOf } = useAccount();
  const [at, setAt] = useState('');
  if (!day.length) return null;
  const l = day.find((x) => keyOf(x) === at) || day[0], g = l.v, ok = !!subOf(g);
  const kinds = (['kmzh', 'pres', 'ws', 'sa'] as Kind[]).filter((k) => l[k]);
  const when = l.date === week().today ? 'Бүгін' : `${'Келесі сабақ'} · ${dm(l.date)}, ${dowOf(l.date)}`;
  return (
    <section className="nx" aria-label="Жақын сабақ">
      {day.length > 1 && (
        <div className="nx__chips" role="group" aria-label="Осы күнгі сабақтар">
          {day.map((x) => <button key={keyOf(x)} type="button" aria-pressed={x === l} onClick={() => { setAt(keyOf(x)); onPick?.(x); }}>{courseShort(x.v)} №{x.disp}</button>)}
        </div>
      )}
      <div className="nx__head">
        <div><small>{when}{day.length > 1 ? '' : <> · <span>{courseName(g)}</span></>}</small><h2>{l.topic}</h2>{l.sub && <p>{l.sub}</p>}</div>
        <Thumb l={l} />
      </div>
      {l.pres && (ok
        ? <Link className="btn btn--lg btn--primary" to={`/board?v=${encodeURIComponent(l.v)}&n=${l.n}&start=1`}><IcBoard />Сабақты бастау</Link>
        : <button className="btn btn--lg btn--primary" type="button" onClick={() => onLock(g)}><IcLock />Сабақты бастау</button>)}
      {kept?.has(keyOf(l)) && swReady() && <p className="nx__kept"><IcDone />Интернет үзілсе де тақтада ашылады</p>}
      {!kinds.length ? <p className="nx__soon">Бұл сабақтың материалы әзірленуде.</p> : <div className="nx__files">
        <span>Жүктеу:</span>
        {kinds.map((k) => ok ? <DownloadAct key={keyOf(l) + k} l={l} kind={k} /> : <button key={k} className="act act--lock" type="button" onClick={() => onLock(g)}><IcLock />{kindLabel(k, l)}</button>)}
      </div>}
      {onDays && <p className="nx__days">Күні ҚТЖ бойынша тұр. <button className="link" type="button" onClick={onDays}>Өз күндерімді белгілеу</button></p>}
    </section>
  );
}
