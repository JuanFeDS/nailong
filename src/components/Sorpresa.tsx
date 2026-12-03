import type { CSSProperties } from 'react'
import { asset } from '../lib/asset'
import { CONFETTI_COLORS } from '../lib/celebracion'

interface Props {
  onClose: () => void
}

const TITLE = '¡Felicidades, Gabi!'
const BALLOONS = ['globo_rojo', 'globo_amarillo', 'globo_turquesa', 'globo_violeta', 'globo_rosa', 'globo_verde', 'globo_estrella', 'globo_corazon']
const PIECES = Array.from({ length: 46 }, (_, index) => ({
  left: (index * 37) % 100,
  delay: -((index * 0.61) % 6),
  duration: 3.4 + (index % 5) * 0.7,
  color: CONFETTI_COLORS[index % CONFETTI_COLORS.length],
  wide: index % 3 === 0,
}))

export function Sorpresa({ onClose }: Props) {
  return (
    <div className="sorpresa" role="dialog" aria-label="Sorpresa para Gabi" onClick={onClose}>
      <div className="sorpresa__rays" />
      {PIECES.map((piece, index) => (
        <span
          key={index}
          className={piece.wide ? 'sorpresa__piece sorpresa__piece--wide' : 'sorpresa__piece'}
          style={{ left: `${piece.left}%`, background: piece.color, animationDelay: `${piece.delay}s`, animationDuration: `${piece.duration}s` } as CSSProperties}
        />
      ))}
      {BALLOONS.map((name, index) => (
        <img
          key={name}
          className="sorpresa__balloon"
          src={asset(`rooms/felicidades/${name}.png`)}
          alt=""
          style={{ left: `${6 + index * 12}%`, animationDelay: `${-index * 1.3}s`, animationDuration: `${7 + (index % 3)}s` }}
        />
      ))}
      <p className="sorpresa__title">
        {[...TITLE].map((letter, index) => (
          <span key={index} className="sorpresa__letter" style={{ animationDelay: `${index * 0.07}s` }}>
            {letter === ' ' ? '\u00a0' : letter}
          </span>
        ))}
      </p>
      <p className="sorpresa__text">Lo lograste, fisio ♥</p>
      <div className="sorpresa__nailong" style={{ backgroundImage: `url(${asset('sprites/nailong/elegante/play.png')})` }} />
      <span className="sorpresa__hint">Toca para entrar</span>
    </div>
  )
}
