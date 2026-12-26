import { useLayoutEffect, useRef, useState } from 'react';
import type { DeckData } from './types';
import SlideView from './Slides';

/* Анимациялы слайд: 1920×1080 сахна, контейнерге сыйғызылады. step — неше рет басылды. */
export type Theme = 'a' | 'b' | 'c';
export const THEMES: { id: Theme; name: string }[] = [{ id: 'a', name: 'Ақ парақ' }, { id: 'b', name: 'Түнгі аспан' }, { id: 'c', name: 'Дәптер' }];

export default function Deck({ data, index, step, theme, stageRef }: { data: DeckData; index: number; step: number; theme: Theme; stageRef?: React.Ref<HTMLDivElement> }) {
  const box = useRef<HTMLDivElement>(null);
  const [fit, setFit] = useState({ k: 0, x: 0, y: 0 });
  useLayoutEffect(() => {
    const el = box.current; if (!el) return;
    const f = () => { const w = el.clientWidth, h = el.clientHeight, k = Math.min(w / 1920, h / 1080); setFit({ k, x: (w - 1920 * k) / 2, y: (h - 1080 * k) / 2 }); };
    f(); const ro = new ResizeObserver(f); ro.observe(el); return () => ro.disconnect();
  }, []);
  const s = data.slides[index];
  const sec = useRef<HTMLElement>(null);
  // мәтін слайдқа сыймаса — сыйғанша біртіндеп кішірейтеміз (суретпен қабаттаспайды, шетінен шықпайды)
  useLayoutEffect(() => {
    const el = sec.current; if (!el) return;
    const run = () => { el.classList.add('dk-measure'); for (const c of Array.from(el.querySelectorAll<HTMLElement>(FIT))) fitBox(c, el); el.classList.remove('dk-measure'); };
    run(); let off = false; document.fonts?.ready.then(() => { if (!off) run(); });
    return () => { off = true; };
  }, [index, data]);
  return (
    <div className="dk-box" ref={box}>
      <div ref={stageRef} className={`dk dk--${theme}`} style={{ transform: `translate(${fit.x}px, ${fit.y}px) scale(${fit.k})`, visibility: fit.k ? 'visible' : 'hidden' }}>
        <section className="dk-slide" key={index} ref={sec}>
          <SlideView s={s} step={step} />
        </section>
      </div>
    </div>
  );
}

/** мәтін тұратын блоктар */
const FIT = '.x-tcard, .x-pad, .x-idea__txt, .x-job__main, .x-ask__card, .x-cover__txt, .x-myth__w, .x-myth__r';
function fitBox(c: HTMLElement, slide: HTMLElement) {
  const kids = Array.from(c.children) as HTMLElement[]; if (!kids.length) return;
  kids.forEach((k) => (k.style.zoom = ''));
  const fits = () => {
    const cr = c.getBoundingClientRect(), sr = slide.getBoundingClientRect(), tol = 2 * (sr.width / 1920);
    const t = Math.max(cr.top, sr.top), b = Math.min(cr.bottom, sr.bottom), r = Math.min(cr.right, sr.right);
    return kids.every((k) => { const q = k.getBoundingClientRect(); return q.height === 0 || (q.top >= t - tol && q.bottom <= b + tol && q.right <= r + tol); });
  };
  for (let z = 0.95; z >= 0.5 && !fits(); z -= 0.05) kids.forEach((k) => (k.style.zoom = String(z)));
}
