import { useState } from 'react';
import { useAccount } from '../../lib/account';
import { CONFIG } from '../../lib/config';
import { IcClose } from '../../ui/icons';

const get = (k: string) => { try { return localStorage.getItem(k); } catch { return null; } };

/** Тақтада кемінде бір сабақ өткізген мұғалімнен пікір сұрау — бір ықшам жол */
export function ReviewAsk({ onOpen }: { onOpen: () => void }) {
  const [hide, setHide] = useState(() => !!get('fs-rv-ask-done') || !get('fs-board-opened'));
  if (hide) return null;
  const close = () => { setHide(true); try { localStorage.setItem('fs-rv-ask-done', '1'); } catch { /* */ } };
  return (
    <div className="strip__row" aria-label="Пікір">
      <span className="strip__k">Пікір</span>
      <span className="strip__t">SABAQTAS көмектесті ме? Әріптестеріңізге айтыңыз</span>
      <button type="button" className="link" onClick={() => { close(); onOpen(); }}>Пікір қалдыру</button>
      <button type="button" className="strip__x" onClick={close} aria-label="Жасыру"><IcClose /></button>
    </div>
  );
}

/** Telegram қосылмаған мұғалімге: апталық еске салуды ұсыну — бір ықшам жол */
export function TgAsk({ onOpen }: { onOpen: () => void }) {
  const { profile } = useAccount();
  const [hide, setHide] = useState(() => !!get('fs-tg-ask-done'));
  if (!CONFIG.telegramBot || hide || !profile?.classes_set || profile.tg_chat_id) return null;
  const close = () => { setHide(true); try { localStorage.setItem('fs-tg-ask-done', '1'); } catch { /* */ } };
  return (
    <div className="strip__row" aria-label="Telegram">
      <span className="strip__k">Telegram</span>
      <span className="strip__t">Ертеңгі сабақты кешке жіберіп отырайық</span>
      <button type="button" className="link" onClick={onOpen}>Қосу</button>
      <button type="button" className="strip__x" onClick={close} aria-label="Жасыру"><IcClose /></button>
    </div>
  );
}
