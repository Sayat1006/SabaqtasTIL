// Кабинеттегі «Апта»: сабағы бар апталар. Демалыста бос апта емес, келесі сабақты апта ашылады.
const DAY = 864e5;
const iso = (t: number) => new Date(t).toISOString().slice(0, 10);
/** күн түсетін аптаның дүйсенбісі */
export const monOf = (d: string) => { const t = Date.parse(d); return iso(t - ((Math.round(t / DAY) + 3) % 7) * DAY); };
export const sunOf = (mon: string) => iso(Date.parse(mon) + 6 * DAY);
/** сабағы бар апталардың дүйсенбілері, ретімен */
export const weeksOf = (ls: { date: string }[]) => [...new Set(ls.map((l) => monOf(l.date)))].sort();
/** ашылатын апта: алда сабағы бар бірінші апта; жыл аяқталса — соңғысы */
export function weekAt(ls: { date: string }[], today: string): string {
  const next = ls.reduce((a, l) => (l.date >= today && (!a || l.date < a) ? l.date : a), '');
  return next ? monOf(next) : weeksOf(ls).pop() || monOf(today);
}
const MON = ['қаңтар', 'ақпан', 'наурыз', 'сәуір', 'мамыр', 'маусым', 'шілде', 'тамыз', 'қыркүйек', 'қазан', 'қараша', 'желтоқсан'];
/** «4–10 қаңтар», «28 қыркүйек – 4 қазан» */
export function weekName(mon: string): string {
  const e = sunOf(mon), a = +mon.slice(8), b = +e.slice(8), m = +mon.slice(5, 7) - 1, n = +e.slice(5, 7) - 1;
  return m === n ? `${a}–${b} ${MON[m]}` : `${a} ${MON[m]} – ${b} ${MON[n]}`;
}
/** «Осы апта», «Келесі апта» не бос */
export function weekTag(mon: string, today: string): string {
  const d = Math.round((Date.parse(mon) - Date.parse(monOf(today))) / (7 * DAY));
  return d === 0 ? 'Осы апта' : d === 1 ? 'Келесі апта' : d === -1 ? 'Өткен апта' : '';
}
