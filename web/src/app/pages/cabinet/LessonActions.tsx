import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAccount } from '../../lib/account';
import { CONFIG } from '../../lib/config';
import { downloadFile, kindLabel, type Kind, type Lesson } from '../../lib/data';
import { openAi } from './AiChat';
import { IcAi, IcBoard, IcBusy, IcDone, IcEye, IcLock, KindIcon } from '../../ui/icons';
import { useToast } from '../../ui/kit';

/** «Қате таптым»: сабақтың атауы жазылған хат терезесін ашады (Cabinet.tsx) */
export const reportLesson = (l: Lesson) => window.dispatchEvent(new CustomEvent('fs-report', { detail: l }));

/** Сабақтың әрекеттері: «Тақтада ашу», «Қарау», «Жүктеу». Жазылымсыз — құлып. */
export default function LessonActions({ l, onView, onLock, noView }: {
  l: Lesson; onView: (l: Lesson) => void; onLock: (course: string) => void; noView?: boolean;
}) {
  const { subOf } = useAccount();
  const [sub, setSub] = useState<'dl' | null>(null);
  useEffect(() => setSub(null), [l.v, l.n]);
  const ok = !!subOf(l.v);
  const kinds = (['kmzh', 'pres', 'ws', 'sa'] as Kind[]).filter((k) => l[k]);
  const board = `/board?v=${encodeURIComponent(l.v)}&n=${l.n}`;
  return (
    <div className="la">
      <div className="la__main">
        {!l.pres ? !kinds.length && <span className="la__soon">Материалы әзірленуде</span> : ok
          ? <Link className="act act--primary" to={board}><IcBoard />Тақтада ашу</Link>
          : <button className="act act--lock" type="button" onClick={() => onLock(l.v)}><IcLock />Тақтада ашу</button>}
        {kinds.length > 0 && <button className="act" type="button" aria-expanded={sub === 'dl'} onClick={() => setSub(sub === 'dl' ? null : 'dl')}><IcDown />Жүктеу</button>}
        {!noView && kinds.length > 0 && <button className="act" type="button" onClick={() => onView(l)}><IcEye />Қарау</button>}
      </div>
      {sub === 'dl' && (
        <div className="la__sub">
          {kinds.map((k) => ok ? <DownloadAct key={k} l={l} kind={k} /> : (
            <button key={k} className="act act--lock" type="button" title="Жазылыммен ашылады" onClick={() => onLock(l.v)}><IcLock />{kindLabel(k, l)}</button>
          ))}
        </div>
      )}
      {ok && kinds.length > 0 && (
        <div className="la__more">
          {CONFIG.ai && <button className="link" type="button" onClick={() => openAi(l)}><IcAi width={15} height={15} />Тапсырма құрастыру</button>}
          <button className="link" type="button" onClick={() => reportLesson(l)}>Қате таптым</button>
        </div>
      )}
    </div>
  );
}

export function DownloadAct({ l, kind, big }: { l: Lesson; kind: Kind; big?: boolean }) {
  const { got, markGot } = useAccount();
  const toast = useToast();
  const [state, setState] = useState<'idle' | 'busy' | 'done'>('idle');
  const key = `${l.v}|${l.n}|${kind}`, Ic = KindIcon[kind];
  const run = async () => {
    setState('busy');
    try {
      const left = await downloadFile(l.v, l.n, kind); markGot(key); window.dispatchEvent(new CustomEvent('fs-downloaded', { detail: l })); setState('done'); setTimeout(() => setState('idle'), 2200);
      if (left !== null) toast(left > 0 ? `Тегін кезең: тағы ${left} файл жүктеуге болады` : 'Тегін кезеңдегі соңғы файл жүктелді');
    }
    catch (e) { toast((e as Error).message); setState('idle'); }
  };
  const cls = big ? 'btn btn--lg btn--primary' : `act${got.has(key) ? ' act--got' : ''}${state === 'done' ? ' act--done' : ''}`;
  return (
    <button className={cls} type="button" onClick={run} disabled={state === 'busy'} title={got.has(key) ? 'Бұрын жүктелген' : 'Жүктеу'}>
      {state === 'busy' ? <IcBusy className="spin" /> : state === 'done' ? <IcDone /> : <Ic />}
      {big ? `${kindLabel(kind, l)} жүктеу` : kindLabel(kind, l)}
    </button>
  );
}

const IcDown = () => <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden><path d="M12 4v11M7 11l5 5 5-5M5 20h14" /></svg>;
