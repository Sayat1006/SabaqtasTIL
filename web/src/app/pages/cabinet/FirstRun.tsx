import { Note } from '../../ui/kit';
import ClassPicker, { useClassPicker } from './ClassPicker';

/** Алғашқы кіру: бір ғана сұрақ, содан кейін бірден жақын сабақ ашылады */
export default function FirstRun({ name, onDone }: { name: string; onDone: () => void }) {
  const p = useClassPicker(true, () => { onDone(); window.scrollTo(0, 0); });
  return (
    <section className="first rise">
      <h1 className="t-title">{`Қош келдіңіз${name ? `, ${name}` : ''}!`}</h1>
      <p>Оқытатын пәніңізді және сабақ күндерін белгілеңіз. Жақын сабағыңыз бірден ашылады.</p>
      <ClassPicker p={p} />
      <div className="first__go">
        <Note>{p.err}</Note>
        <button className="btn btn--lg btn--primary btn--block" type="button" onClick={p.save} disabled={p.busy}>Сабағымды ашу</button>
        <button className="link" type="button" onClick={onDone}>Кейін белгілеймін</button>
      </div>
    </section>
  );
}
