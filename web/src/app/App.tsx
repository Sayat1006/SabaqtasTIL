import { Component, Suspense, lazy, useEffect, type ReactNode } from 'react';
import { Navigate, BrowserRouter, Link, Route, Routes, useLocation } from 'react-router-dom';
import { AccountProvider } from './lib/account';
import { ToastProvider } from './ui/kit';
import { Footer, Nav } from './ui/Layout';
import Landing from './pages/Landing';

/* Бір қосымша: басты бет, кабинет, тақта, үлгілер, құжаттар, әкімші. */
const Cabinet = lazy(() => import('./pages/cabinet/Cabinet'));
const Board = lazy(() => import('./pages/Board'));
const Samples = lazy(() => import('./pages/Samples'));
const Legal = lazy(() => import('./pages/Legal'));
const Admin = lazy(() => import('./pages/Admin'));
const Join = lazy(() => import('./pages/Join'));
const Remote = lazy(() => import('./pages/Remote'));
const Homework = lazy(() => import('./pages/Homework'));
const School = lazy(() => import('./pages/School'));

const titles = (): Record<string, string> => ({ '/': 'SABAQTAS Тіл', '/app': 'Кабинет · SABAQTAS Тіл', '/samples': 'Тегін үлгілер · SABAQTAS Тіл', '/admin': 'Әкімші · SABAQTAS Тіл' });

function Titles() {
  const { pathname } = useLocation();
  useEffect(() => { const t = titles(); if (t[pathname]) document.title = t[pathname]; }, [pathname]);
  return null;
}

/** Бет бөлігі жүктелмей қалса (интернет үзілді, жаңа нұсқа шықты) — ақ экран орнына түсінікті хабар */
class Guard extends Component<{ children: ReactNode }, { err: boolean }> {
  state = { err: false };
  static getDerivedStateFromError() { return { err: true }; }
  /** Мұғалім бетті ашық қалдырған кезде сайт жаңарса, ескі бөліктер табылмайды: бетті өзіміз бір рет қайта жүктейміз */
  componentDidCatch(e: Error) {
    if (!/dynamically imported module|module script|preload CSS/i.test(e?.message || '') || !navigator.onLine) return;
    try { const k = 'fs-chunk-reload'; if (Date.now() - +(sessionStorage.getItem(k) || 0) < 60000) return; sessionStorage.setItem(k, String(Date.now())); location.reload(); } catch { /* хабар мен батырма қалады */ }
  }
  render() {
    if (!this.state.err) return this.props.children;
    return (
      <div className="shell"><main className="container notfound">
        <h1 className="t-title">Бет жүктелмеді</h1>
        <p className="t-muted">Интернет байланысын тексеріп, бетті қайта жүктеңіз.</p>
        <button className="btn btn--primary" type="button" onClick={() => location.reload()}>Қайта жүктеу</button>
      </main></div>
    );
  }
}

function NotFound() {
  return (
    <div className="shell">
      <Nav />
      <main className="container notfound">
        <h1 className="t-title">Бет табылмады</h1>
        <p className="t-muted">Сілтеме ескірген немесе қате терілген болуы мүмкін.</p>
        <Link className="btn btn--primary" to="/">Басты бет</Link>
      </main>
      <Footer />
    </div>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <ToastProvider>
        <AccountProvider>
          <Titles />
          <Guard>
          <Suspense fallback={null}>
            <Routes>
              <Route path="/" element={<Landing />} />
              <Route path="/app" element={<Cabinet />} />
              <Route path="/board" element={<Board />} />
              <Route path="/samples" element={<Samples />} />
              <Route path="/oferta" element={<Legal doc="oferta" />} />
              <Route path="/privacy" element={<Legal doc="privacy" />} />
              <Route path="/admin" element={<Admin />} />
              <Route path="/s" element={<Join />} />
              <Route path="/r" element={<Remote />} />
              <Route path="/h" element={<Homework />} />
              <Route path="/class" element={<School />} />
              {/* мұғалім мекенжайды өзі терсе */}
              <Route path="/login" element={<Navigate to="/app" replace />} />
              <Route path="/register" element={<Navigate to="/app?signup" replace />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </Suspense>
          </Guard>
        </AccountProvider>
      </ToastProvider>
    </BrowserRouter>
  );
}
