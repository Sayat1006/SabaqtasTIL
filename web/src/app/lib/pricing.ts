/* Бағалар: дерекқордағы prices кестесінен (әкімші панельден қойылады). Бастапқы баға кодта жазылмайды: әкімші қоймайынша
   сайтта «бағасы жақында» деп тұрады. Төленетін соманы әрдайым дерекқор есептейді (request_subscription), мұнда тек көрсету үшін. */
import { useEffect, useState } from 'react';
import { ALL, CONFIG, COURSE_IDS, week } from './config';
import { sb } from './data';

export type Plan = 'month' | 'year';
export interface PriceRow { plan: Plan; course: string; price: number | null; sale_price: number | null; sale_until: string | null }

const EMPTY: PriceRow[] = (['month', 'year'] as Plan[]).flatMap((plan) => [...COURSE_IDS, ALL].map((course) => ({ plan, course, price: null, sale_price: null, sale_until: null })));

let cache: Promise<PriceRow[]> | null = null;
export function loadPrices(force = false) {
  if (!CONFIG.ready) return Promise.resolve(EMPTY);
  if (!cache || force) {
    cache = Promise.resolve(sb.from('prices').select('plan,course,price,sale_price,sale_until')).then(({ data, error }) => (error || !data?.length ? EMPTY : data as PriceRow[])).catch(() => EMPTY);
  }
  return cache;
}
export function usePrices() {
  const [rows, setRows] = useState<PriceRow[]>(EMPTY);
  useEffect(() => { let on = true; void loadPrices().then((r) => on && setRows(r)); return () => { on = false; }; }, []);
  return rows;
}

/** бағаның нақты мәні: жеңілдік әрекет етсе — жеңілдік бағасы */
export function rowNow(r?: PriceRow): { now: number | null; old: number | null; until: string | null } {
  if (!r) return { now: null, old: null, until: null };
  const sale = r.sale_price != null && (!r.sale_until || r.sale_until >= week().today);
  return sale ? { now: r.sale_price, old: r.price, until: r.sale_until } : { now: r.price, old: null, until: null };
}
export const findRow = (rows: PriceRow[], plan: Plan, course: string) => rows.find((r) => r.plan === plan && r.course === course);
export const priceNow = (rows: PriceRow[], plan: Plan, course: string) => rowNow(findRow(rows, plan, course)).now;
/** барлық курстың осы мерзімге бағасы қойылған ба */
export const hasPrices = (rows: PriceRow[], plan: Plan) => COURSE_IDS.every((c) => priceNow(rows, plan, c) != null);

/** таңдалған курстардың бағасы (бәрі бірге болса — жиынтық баға, бар болса) */
export function priceOf(rows: PriceRow[], plan: Plan, courses: string[]) {
  const cs = [...new Set(courses)];
  if (COURSE_IDS.every((c) => cs.includes(c))) { const b = priceNow(rows, plan, ALL); if (b != null) return b; }
  return cs.reduce((s, c) => s + (priceNow(rows, plan, c) || 0), 0);
}
/** курстарды жеке алғандағы баға (жиынтық бағаның үнемін көрсету үшін) */
export const separateSum = (rows: PriceRow[], plan: Plan) => COURSE_IDS.reduce((s, c) => s + (priceNow(rows, plan, c) || 0), 0);
