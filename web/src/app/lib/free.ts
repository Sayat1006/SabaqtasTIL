import { useEffect, useState } from 'react';
import { CONFIG, COURSE_IDS, week } from './config';
import { dmy, sb, type FreePeriod } from './data';

let cache: Promise<FreePeriod | null> | null = null;
const load = () => (cache ||= (async () => {
  if (!CONFIG.ready) return null;
  const day = week().today;
  const { data } = await sb.from('free_periods').select('*').eq('active', true).lte('starts', day).gte('ends', day).order('ends', { ascending: false }).limit(1);
  const f = (data as FreePeriod[] | null)?.[0] || null;
  return f && f.courses.length === COURSE_IDS.length ? f : null; // жеке пәндерге берілген кезең басты бетте айтылмайды
})().catch(() => null));

/** Тіркелмеген келушіге айтылатын тегін мерзім: әкімші ашқан тегін кезең жүріп жатса — соның мерзімі, әйтпесе 3 күндік сынақ */
export function useFreeOffer() {
  const [f, setF] = useState<FreePeriod | null>(null);
  useEffect(() => { let off = false; void load().then((x) => { if (!off) setF(x); }); return () => { off = true; }; }, []);
  if (!f) return {
    cta: '3 күн тегін бастау', title: '3 күн тегін.', till: '',
    text: `Тіркелсеңіз, 3 күн бойы екі пәннің материалдары мен тақта тегін. ${CONFIG.trialFiles} файлға дейін жүктеуге болады, қарауға шектеу жоқ.`,
  };
  const d = dmy(f.ends), n = f.max_files;
  return {
    cta: 'Тегін бастау', title: `${d} дейін тегін.`, till: `${d} дейін тегін. `,
    text: `Қазір тегін кезең: ${d} дейін екі пәннің материалдары мен тақта ашық.${n != null ? ` ${n} файлға дейін жүктеуге болады, қарауға шектеу жоқ.` : ''}`,
  };
}
