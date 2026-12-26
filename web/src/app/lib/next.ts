import type { Lesson } from './data';

export const keyOf = (l: Pick<Lesson, 'v' | 'n'>) => `${l.v}|${l.n}`;

/** Мұғалімнің жақын сабақ күні: бүгін сабақ болса — бүгін, әйтпесе келесі сабақ күні */
export function nextDay(lessons: Lesson[], courses: string[], today: string): Lesson[] {
  const my = lessons.filter((l) => courses.includes(l.v) && l.date >= today);
  const day = my.map((l) => l.date).sort()[0];
  return my.filter((l) => l.date === day).sort((a, b) => a.grade - b.grade || a.v.localeCompare(b.v) || a.n - b.n);
}
