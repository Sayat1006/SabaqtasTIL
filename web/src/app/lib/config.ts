/* ===== Сайттың баптаулары =====
   Дерекқор мен байланыс деректері Vercel-дегі айнымалылардан алынады (web/.env.example). Мұнда құпия кілт жазылмайды:
   VITE_SUPABASE_KEY — ашық (publishable) кілт, ол браузерге арналған. */
const env = import.meta.env as Record<string, string | undefined>;
const e = (k: string) => (env['VITE_' + k] || '').trim();
export const CONFIG = {
  supabaseUrl: e('SUPABASE_URL') || 'http://localhost:54321',
  supabaseKey: e('SUPABASE_KEY') || 'none',
  /** дерекқор қосылған ба: қосылмаса, кіру мен тіркелу жабық тұрады */
  ready: !!(e('SUPABASE_URL') && e('SUPABASE_KEY')),
  pay: e('PAY_NUMBER'), // аударым нөмірі
  payName: e('PAY_NAME'), // алушының аты
  whatsapp: e('WHATSAPP').replace(/\D/g, ''), // тек цифрлар
  telegram: e('TELEGRAM').replace(/^@/, ''), // байланыс логині
  telegramBot: e('TELEGRAM_BOT').replace(/^@/, ''), // хабарлама боты
  ai: e('AI') === '1', // ЖИ-көмекші: серверде API кілті қойылған соң ғана 1
  legalName: e('LEGAL_NAME'), // оферта мен құпиялылық саясатындағы деректеме
  siteUrl: e('SITE_URL') || (typeof location === 'undefined' ? '' : location.origin),
  /** тегін 3 күнде жүктеуге болатын файл саны (api/download.js-пен бірдей) */
  trialFiles: 20,
  googleLogin: false, // Supabase-те Google провайдері қосылған соң true етіңіз
};

/* ───────── Курстар: пән + сынып ─────────
   Жазылым, баға, кесте мен материал осы id-мен жүреді. Жаңа сынып қосу үшін COURSES-ке бір жол
   (және api/_courses.js пен дерекқордағы courses кестесіне бір жол) қосылады. */
export type Subject = 'til' | 'adebiet';
export const SUBJECT: Record<Subject, { name: string; short: string }> = {
  til: { name: 'Қазақ тілі', short: 'Тіл' },
  adebiet: { name: 'Қазақ әдебиеті', short: 'Әдебиет' },
};
export interface Course { id: string; subj: Subject; grade: number; hours: number; /** «Қазақ тілі, 5-сынып» */ label: string; /** «Тіл 5» */ short: string }
const course = (subj: Subject, grade: number, hours: number): Course =>
  ({ id: `${subj}-${grade}`, subj, grade, hours, label: `${SUBJECT[subj].name}, ${grade}-сынып`, short: `${SUBJECT[subj].short} ${grade}` });
export const COURSES: Course[] = [course('til', 5, 3), course('adebiet', 5, 2)];
export const COURSE = Object.fromEntries(COURSES.map((c) => [c.id, c])) as Record<string, Course>;
export const COURSE_IDS = COURSES.map((c) => c.id);
/** Барлық курс бірге алынғандағы бағаның кілті (prices кестесі) */
export const ALL = 'all';
export const courseName = (id: string) => COURSE[id]?.label || id;
export const courseShort = (id: string) => COURSE[id]?.short || id;
export const courseNames = (ids: string[]) => ids.map(courseName).join('; ');
export const sortCourses = (ids: Iterable<string>) => { const s = new Set(ids); return COURSE_IDS.filter((c) => s.has(c)); };
/** Оқушылар тізіміндегі параллель */
export const GRADES = [5, 6, 7, 8, 9, 10, 11] as const;

/** Осы апта (дүйсенбі–жексенбі); сенбі мен жексенбіде келесі апта да қосылады. api/download.js ішіндегі ережемен бірдей. */
export function week(now = Date.now()) {
  const t = new Date(now + 5 * 3600 * 1000); // Қазақстан уақыты, UTC+5
  const today = t.toISOString().slice(0, 10);
  const dow = (t.getUTCDay() + 6) % 7; // 0 = дүйсенбі
  const mon = new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() - dow));
  const end = new Date(mon.getTime() + (dow >= 5 ? 13 : 6) * 86400000);
  return { today, from: mon.toISOString().slice(0, 10), to: end.toISOString().slice(0, 10) };
}
