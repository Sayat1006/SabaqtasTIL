import { useEffect, useRef, useState, type ReactNode } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useUnread } from '../lib/comms';
import { useAccount } from '../lib/account';
import { sb } from '../lib/data';
import { CONFIG } from '../lib/config';
import { Mark } from './icons';

export function Brand() {
  return <Link className="brand" to="/"><Mark />SABAQTAS<em>Тіл</em></Link>;
}

/** Жоғарғы жолақ: сол жақта белгі, оң жақта беттің өз әрекеттері */
export function Nav({ plain, children }: { plain?: boolean; children?: ReactNode }) {
  return (
    <header className={`nav${plain ? ' nav--plain' : ''}`}>
      <div className="container nav__in">
        <Brand />
        <div className="nav__right">{children}</div>
      </div>
    </header>
  );
}

/** Кабинеттің парақшаларын кез келген беттен ашу (Cabinet.tsx тыңдайды) */
export type SheetId = 'subscribe' | 'classes' | 'tg' | 'profile' | 'review' | 'chat';
export function openSheet(id: SheetId) {
  try { sessionStorage.setItem('fs-sheet', id); } catch { /* */ }
  window.dispatchEvent(new Event('fs-sheet'));
}

/** Кабинеттің жоғарғы жолағы: профиль мәзірі (жазылым, сабақ кестесі, оқушылар, Telegram, профиль, шығу) */
export function AccountNav() {
  const { session, profile, startRecovery } = useAccount();
  const nav = useNavigate();
  const { pathname } = useLocation();
  const [open, setOpen] = useState(false);
  const unread = useUnread(session?.user.id);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    const f = (e: Event) => { if (!box.current?.contains(e.target as Node)) setOpen(false); };
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') setOpen(false); };
    document.addEventListener('pointerdown', f); document.addEventListener('keydown', k);
    return () => { document.removeEventListener('pointerdown', f); document.removeEventListener('keydown', k); };
  }, [open]);
  if (!session) return <Nav />;
  const name = profile?.full_name || session.user.email || '';
  const go = (id: SheetId) => { setOpen(false); openSheet(id); if (pathname !== '/app') nav('/app'); };
  return (
    <Nav>
      <div className="umenu" ref={box}>
        <button type="button" className="umenu__btn" aria-haspopup="menu" aria-expanded={open} onClick={() => setOpen(!open)}>
          <span className="umenu__av" aria-hidden>{(name.split(' ')[1] || name)[0]?.toUpperCase()}{unread > 0 && <i className="umenu__dot" />}</span><span className="umenu__name">{name}</span><i className="umenu__chev" aria-hidden />
        </button>
        {open && (
          <div className="umenu__list" role="menu">
            <button role="menuitem" type="button" onClick={() => go('subscribe')}>Жазылым</button>
            <Link role="menuitem" to="/class" onClick={() => setOpen(false)}>Оқушыларым мен қорытындылар</Link>
            <button role="menuitem" type="button" onClick={() => go('classes')}>Сабақ кестем</button>
            {CONFIG.telegramBot && <button role="menuitem" type="button" onClick={() => go('tg')}>Telegram</button>}
            <button role="menuitem" type="button" onClick={() => go('profile')}>Профиль</button>
            <button role="menuitem" type="button" onClick={() => { setOpen(false); startRecovery(); nav('/app'); }}>Құпиясөзді ауыстыру</button>
            <button role="menuitem" type="button" onClick={() => go('chat')}>Әкімшіге жазу{unread > 0 && <span className="umenu__badge">{unread}</span>}</button>
            <button role="menuitem" type="button" onClick={() => go('review')}>Пікір қалдыру</button>
            {profile?.is_admin && <Link role="menuitem" to="/admin" onClick={() => setOpen(false)}>Әкімші</Link>}
            <hr />
            <button role="menuitem" type="button" className="umenu__out" onClick={async () => { setOpen(false); await sb.auth.signOut(); nav('/app'); }}>Шығу</button>
          </div>
        )}
      </div>
    </Nav>
  );
}

export function Footer({ children }: { children?: ReactNode }) {
  return (
    <footer className="footer">
      <div className="container footer__in">
        <span>© 2026 SABAQTAS Тіл</span>
        <nav>
          {children}
          <Link to="/samples">Үлгілер</Link>
          <Link to="/oferta">Оферта</Link>
          <Link to="/privacy">Құпиялылық</Link>
        </nav>
      </div>
    </footer>
  );
}
