import type { Lesson } from './data';

/* Бөлімнің түсі мен белгісі (styles/tokens.css → .fam--…). Қазақ тілі — тіл саласы бойынша (ҚТЖ бөлім атауының соңында жазылған),
   Қазақ әдебиеті — бөлім бойынша. */
export type Fam = 'sound' | 'word' | 'form' | 'syntax' | 'folk' | 'poem' | 'prose' | 'home' | 'test';
const RULES: [Fam, RegExp][] = [
  ['sound', /фонетика/i], ['word', /лексика/i], ['form', /морфология/i], ['syntax', /синтаксис/i],
  ['folk', /асыл сөз/i], ['poem', /қайнар бұлағы/i], ['prose', /асыл қасиет/i], ['home', /отбасы құндылықтары/i],
];
export const famOf = (bolim: string): Fam => RULES.find(([, re]) => re.test(bolim))?.[0] || 'word';
export const famOfLesson = (l: Lesson): Fam => famOf(l.bolim);
export const FAM_NAME: Record<Fam, string> = { sound: 'Фонетика', word: 'Лексика', form: 'Морфология', syntax: 'Синтаксис', folk: 'Ауыз әдебиеті', poem: 'Тәрбие', prose: 'Адамгершілік', home: 'Отбасы', test: 'Бағалау' };
export const famName = (f: Fam) => FAM_NAME[f];
/** Сабақтың шағын суреті (tools/publish.py жасайды); материалы дайын емес сабақта болмайды */
export const thumbOf = (l: Lesson) => (l.pres ? `/th/${l.v}-${l.n}.webp` : null);
/** Кемінде бір материалы дайын ба */
export const isReady = (l: Lesson) => l.kmzh || l.pres || l.ws || !!l.sa;
