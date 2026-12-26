import { describe, expect, it } from 'vitest';
import { nextDay } from './next';
import type { Lesson } from './data';

const l = (v: string, n: number, date: string) => ({ v, n, date, grade: +v.split('-')[1], disp: String(n), topic: '', bolim: '' }) as unknown as Lesson;
const all = [l('til-6', 2, '2026-12-24'), l('til-6', 1, '2026-12-22'), l('til-5', 5, '2026-12-24'), l('adebiet-5', 1, '2026-12-22')];
const ids = (x: Lesson[]) => x.map((a) => `${a.v}:${a.n}`);
describe('nextDay', () => {
  it('бүгін сабақ болса — тек бүгінгі, тек өз курстары', () => expect(ids(nextDay(all, ['til-5', 'til-6'], '2026-12-22'))).toEqual(['til-6:1']));
  it('бүгін болмаса — келесі күн, сынып ретімен', () => expect(ids(nextDay(all, ['til-5', 'til-6'], '2026-12-23'))).toEqual(['til-5:5', 'til-6:2']));
  it('алда сабақ қалмаса — бос', () => expect(nextDay(all, ['til-5'], '2027-06-01')).toEqual([]));
});
