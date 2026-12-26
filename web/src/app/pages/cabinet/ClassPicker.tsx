import { useState } from 'react';
import { useAccount } from '../../lib/account';
import { COURSES, GRADES, SUBJECT, sortCourses } from '../../lib/config';
import { sb } from '../../lib/data';
import type { Days } from '../../lib/days';
import { useToast } from '../../ui/kit';

const WD = ['Дс', 'Сс', 'Ср', 'Бс', 'Жм', 'Сб'];
const FULL = ['дүйсенбі', 'сейсенбі', 'сәрсенбі', 'бейсенбі', 'жұма', 'сенбі'];

/** Пәндер, сыныптар мен олардың сабақ күндері: алғашқы кіру экраны мен «Сабақ кестем» терезесіне ортақ */
export function useClassPicker(blank: boolean, onSaved: () => void) {
  const { profile, session, patchProfile } = useAccount();
  const start = () => ({ vs: new Set(blank ? [] : profile?.courses || []), days: { ...(profile?.days || {}) } as Days });
  const [d, setD] = useState(start);
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  const toast = useToast();
  const save = async () => {
    const vs = sortCourses(d.vs);
    if (!vs.length) return setErr('Кемінде бір пәнді таңдаңыз.');
    const days: Days = Object.fromEntries(vs.filter((v) => d.days[v]?.length).map((v) => [v, d.days[v]]));
    setBusy(true); setErr('');
    const { error } = await sb.from('profiles').update({ courses: vs, classes_set: true, days }).eq('id', session!.user.id);
    setBusy(false);
    if (error) return setErr('Сақтау мүмкін болмады: ' + error.message);
    patchProfile({ courses: vs, classes_set: true, days }); toast('Сақталды'); onSaved();
  };
  return { d, setD, err, setErr, busy, save, reset: () => { setD(start()); setErr(''); } };
}

export default function ClassPicker({ p }: { p: ReturnType<typeof useClassPicker> }) {
  const { d, setD, setErr } = p;
  const toggle = (id: string, on: boolean) => { const vs = new Set(d.vs); if (on) vs.add(id); else vs.delete(id); setD({ ...d, vs }); setErr(''); };
  const day = (v: string, n: number) => {
    const cur = d.days[v] || [];
    setD({ ...d, days: { ...d.days, [v]: cur.includes(n) ? cur.filter((x) => x !== n) : [...cur, n].sort() } });
  };
  return (
    <div className="classes">
      {GRADES.flatMap((g) => COURSES.filter((c) => c.grade === g)).map((c) => {
        const on = d.vs.has(c.id);
        return (
          <div key={c.id} className={`cls${on ? ' cls--on' : ''}`}>
            <label className="cls__head">
              <span className="cls__n">{c.grade}</span>
              <span className="cls__t"><b>{SUBJECT[c.subj].name}</b><small>{c.grade}-сынып, аптасына {c.hours} сағат</small></span>
              <input type="checkbox" className="switch" checked={on} onChange={(e) => toggle(c.id, e.target.checked)} />
            </label>
            {on && (
              <div className="cls__opts">
                <div className="cls__days" role="group" aria-label={`${c.label}: сабақ күндері`}>
                  <span>Қай күні сабақ бар?</span>
                  <div>{WD.map((t, i) => <button key={i} type="button" aria-pressed={(d.days[c.id] || []).includes(i + 1)} aria-label={FULL[i]} onClick={() => day(c.id, i + 1)}>{t}</button>)}</div>
                </div>
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
