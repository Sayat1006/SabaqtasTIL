import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { FAM_NAME, famOf } from './topic';
import { FAM_ICON } from '../../shared/famIcon';
import { COURSE_IDS } from './config';

const all = JSON.parse(readFileSync(new URL('../../../../public/lessons.json', import.meta.url), 'utf8')) as { v: string; n: number; bolim: string; date: string }[];
describe('сабақтар тізімі', () => {
  it('тіл салалары бойынша бөлінеді', () => { expect(famOf('Қиял әлемі. Морфология')).toBe('form'); expect(famOf('Отбасы құндылықтары')).toBe('home'); expect(famOf('Отбасылық дәстүрлер мен мерекелер. Лексика')).toBe('word'); });
  it('әр бөлімнің атауы мен белгісі бар', () => { for (const l of all) { const f = famOf(l.bolim); expect(FAM_NAME[f]).toBeTruthy(); expect(FAM_ICON[f]).toBeTruthy(); } });
  it('курстар белгілі, нөмірлер ретімен, күндер кемімейді', () => {
    expect([...new Set(all.map((l) => l.v))].sort()).toEqual([...COURSE_IDS].sort());
    for (const c of COURSE_IDS) { const x = all.filter((l) => l.v === c); x.forEach((l, i) => { expect(l.n).toBe(i + 1); if (i) expect(l.date >= x[i - 1].date).toBe(true); }); }
  });
});
