/** Слайд суреті: 3D сахна (public/art/<id>.webp) */
export default function Art({ id, className = '' }: { id: string; className?: string }) {
  return <img className={`x-art ${className}`} src={`/art/${id}.webp`} alt="" draggable={false} decoding="async" />;
}
