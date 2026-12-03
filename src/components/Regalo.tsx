import { useEffect, useRef, useState } from 'react'
import { asset } from '../lib/asset'
import { supabase } from '../lib/supabase'

interface Props {
  isGabi: boolean
  onClaimed: () => void
  onPlay: () => void
  onClose: () => void
}

export function Regalo({ isGabi, onClaimed, onPlay, onClose }: Props) {
  const [coins, setCoins] = useState<number | null>(null)
  const claimed = useRef(onClaimed)
  claimed.current = onClaimed

  useEffect(() => {
    supabase.rpc('claim_special', { bonus: 'gift', score: 0 }).then(({ data }) => {
      const granted = typeof data === 'number' ? data : 0
      setCoins(granted)
      if (granted > 0) claimed.current()
    })
  }, [])

  const message =
    coins === null
      ? 'Abriendo…'
      : coins > 0
        ? `+${coins} monedas de parte de Nailong`
        : isGabi
          ? 'Este regalo ya lo abriste'
          : 'Este regalo es para Gabi ♥'

  return (
    <div className="regalo" role="dialog" aria-label="Regalo" onClick={onClose}>
      <div className="regalo__card" onClick={(event) => event.stopPropagation()}>
        <img className="regalo__img" src={asset('rooms/tesis/regalo.png')} alt="" />
        <p className="regalo__title">¡Un regalo para ti!</p>
        <p className="regalo__text">{message}</p>
        <p className="regalo__hint">Hay 3 minijuegos de la tesis que dan 100 monedas cada uno.</p>
        <button className="btn" onClick={onPlay}>
          Jugar minijuegos
        </button>
        <button className="ghost" onClick={onClose}>
          Cerrar
        </button>
      </div>
    </div>
  )
}
