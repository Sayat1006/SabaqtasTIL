import { expect, test } from 'vitest';
import { monOf, weekAt, weekName, weekTag, weeksOf } from './weeks';
const L = ['2026-12-23', '2026-12-25', '2027-01-04', '2027-01-06'].map((date) => ({ date }));
test('апталар', () => {
  expect(monOf('2027-01-10')).toBe('2027-01-04'); expect(monOf('2027-01-04')).toBe('2027-01-04');
  expect(weeksOf(L)).toEqual(['2026-12-21', '2027-01-04']);
  expect(weekAt(L, '2026-12-24')).toBe('2026-12-21');
  expect(weekAt(L, '2026-12-26')).toBe('2027-01-04'); // демалыс: келесі сабақты апта
  expect(weekAt(L, '2027-06-01')).toBe('2027-01-04'); expect(weekAt([], '2027-01-05')).toBe('2027-01-04');
  expect(weekName('2027-01-04')).toBe('4–10 қаңтар'); expect(weekName('2026-09-28')).toBe('28 қыркүйек – 4 қазан');
  expect(weekTag('2027-01-04', '2026-12-28')).toBe('Келесі апта'); expect(weekTag('2026-12-28', '2027-01-03')).toBe('Осы апта'); expect(weekTag('2027-01-04', '2026-12-23')).toBe('');
});
