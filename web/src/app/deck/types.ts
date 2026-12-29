/* Анимациялы слайдтың мазмұны (materials/decks/{v}-{n}.json). Сол мазмұннан жүктейтін .pptx те жасалады (ulgi/_src/build.py).
   Бір слайд = бір ой: үлкен сурет, аз мәтін. art — public/art/<id>.webp. */

export interface Quote { text: string; /** авторы мен дереккөзі: міндетті */ by: string }
/** Мұғалімге арналған жазба: экранда емес, жазбада */
interface N { notes?: string; tag?: string; /** суретте жазу бар: қиылмай, толық көрінеді */ fit?: 1 }

export type Slide =
  | (N & { t: 'cover'; kicker: string; title: string; art: string; sub?: string })
  | (N & { t: 'ask'; q: string; art: string; answer?: string })
  | (N & { t: 'aims'; title: string; items: string[] })
  | (N & { t: 'trio'; title: string; items: { name: string; art: string; text: string }[] })
  | (N & { t: 'idea'; kicker?: string; title: string; text?: string; list?: string[]; art: string; chips?: string[]; flip?: boolean })
  /** w — бағандардың ені (үлесі), hide — басқанда жол-жолымен ашылатын бағандар */
  | (N & { t: 'table'; title: string; head: string[]; w: number[]; hide: number[]; rows: string[][] })
  | (N & Quote & { t: 'quote'; art: string })
  | (N & { t: 'poll'; q: string; opts: string[]; ok: number; art?: string })
  | (N & { t: 'myth'; wrong: string; right: string; why: string })
  | (N & { t: 'job'; level: 'A' | 'B' | 'C'; q: string; answer: string; art?: string; /** сөйлемнің басы: оқушыға тірек */ starts?: string[] })
  /** сұрыптау: басқанда бір сөз өз бағанына түседі; chips — [сөз, баған] */
  | (N & { t: 'sort'; title: string; cols: string[]; chips: [string, number][] })
  /** ретке қою: items — экрандағы ретімен [мәтін, дұрыс орны] */
  | (N & { t: 'order'; level: 'A' | 'B' | 'C'; title: string; items: [string, number][]; art: string })
  /** «Бұл кім?»: белгілер бір-бірлеп ашылады, соңында жауабы мен суреті */
  | (N & { t: 'who'; title: string; clues: string[]; answer: string; art: string })
  /** жұптық не топтық жұмыс */
  | (N & { t: 'team'; kicker: string; title: string; items: { name: string; list: string[] }[]; out: string })
  | (N & { t: 'sum'; title: string; items: { art: string; text: string }[] })
  | (N & { t: 'home'; title: string; items: [string, string][] })
  | (N & { t: 'stars'; title: string; items: (string | [string, string])[] })
  | (N & { t: 'bye'; title: string; art: string; quote?: Quote });

export interface DeckData { v: string; n: number; grade: number; topic: string; slides: Slide[];
  /** Сабақтың тесті: [сұрақ, нұсқалар, дұрыс жауап] */
  quiz?: [string, string[], string][] }

/** Слайдтағы «басу» саны: әр басу келесі элементті көрсетеді */
export function stepsOf(s: Slide): number {
  switch (s.t) {
    case 'ask': return s.answer ? 1 : 0;
    case 'aims': case 'trio': case 'sum': return s.items.length;
    case 'idea': return (s.list?.length || 0) + (s.chips?.length ? 1 : 0);
    case 'table': return s.hide.length ? s.rows.length : 0;
    case 'poll': case 'job': return 1;
    case 'myth': return 2;
    case 'sort': return s.chips.length;
    case 'order': return s.items.length;
    case 'who': return s.clues.length + 1;
    default: return 0;
  }
}
