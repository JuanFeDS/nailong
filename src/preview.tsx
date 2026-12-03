import { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { Room } from './components/Room'
import { Sorpresa } from './components/Sorpresa'
import { FLOORS, type FloorId, type HouseItem, isPlace, type ItemKind, type Place, WALLS, type WallId } from './lib/house'
import { WINDOW_NAMES, type WindowName } from './lib/weather'
import './style.css'

const params = new URLSearchParams(location.search)
const requested = params.get('w') as WindowName | null
const windowName = requested && WINDOW_NAMES.includes(requested) ? requested : 'day'
const sleeping = params.get('sleep') === '1'
const editing = params.get('edit') === '1'
const wall = (WALLS.find((option) => option.id === params.get('wall'))?.id ?? 'blue') as WallId
const floor = (FLOORS.find((option) => option.id === params.get('floor'))?.id ?? 'wood') as FloorId

const DEFAULT_LAYOUT: [ItemKind, number, number][] = [
  ['rug', 360, 300], ['clock', 170, 86], ['wallshelf', 385, 100], ['bookshelf', 480, 168],
  ['sidetable', 330, 190], ['pouf', 470, 270], ['armchair', 585, 305], ['toybox', 200, 336],
  ['frame', 310, 84], ['plant', 44, 340], ['bed', 100, 236], ['bowl', 500, 330], ['ball', 300, 344], ['door', 582, 156], ['backdoor', 232, 156],
]

const PATIO_LAYOUT: [ItemKind, number, number][] = [
  ['gate', 476, 180], ['swing', 170, 285], ['goal', 830, 262], ['soccerball', 720, 322],
]

const ROOM_DOORS: [ItemKind, number, number][] = [
  ['door_bedroom', 90, 156], ['door_kitchen', 400, 156], ['door_bathroom', 160, 156], ['door_playroom', 470, 156],
]

const ROOM_FIXTURES: [Place, ItemKind, number, number][] = [
  ['bedroom', 'bed', 300, 262], ['bedroom', 'nightstand', 400, 236],
  ['kitchen', 'fridge', 120, 214], ['kitchen', 'stove', 230, 214],
  ['bathroom', 'bathtub', 220, 250], ['bathroom', 'sink', 400, 214],
  ['playroom', 'arcade', 150, 222], ['playroom', 'slide', 340, 266],
  ...(['bedroom', 'kitchen', 'bathroom', 'playroom'] as const).map((room): [Place, ItemKind, number, number] => [room, 'exitdoor', 560, 156]),
]

function Preview() {
  const [waterTrigger, setWaterTrigger] = useState<{ id: number; slot: number } | null>(null)
  useEffect(() => {
    if (!params.get('water')) return
    const timer = window.setTimeout(() => setWaterTrigger({ id: 1, slot: 0 }), 1500)
    return () => window.clearTimeout(timer)
  }, [])
  useEffect(() => {
    if (!params.get('kick')) return
    const timers: number[] = []
    const clickAt = (viewX: number, viewY: number) => {
      const canvas = document.querySelector('canvas')!
      const rect = canvas.getBoundingClientRect()
      canvas.dispatchEvent(
        new MouseEvent('click', {
          bubbles: true,
          clientX: rect.left + (viewX / canvas.width) * rect.width,
          clientY: rect.top + (viewY / 360) * rect.height,
        }),
      )
    }
    ;[600, 700, 800, 900].forEach((delay) => timers.push(window.setTimeout(() => clickAt(345, 215), delay)))
    timers.push(window.setTimeout(() => clickAt(720 - 592, 315), 1200))
    return () => timers.forEach((timer) => window.clearTimeout(timer))
  }, [])
  const [surprise, setSurprise] = useState(params.has('sorpresa'))
  const [burst, setBurst] = useState(0)
  const requestedPlace = params.get('place') ?? 'room'
  const [place, setPlace] = useState<Place>(isPlace(requestedPlace) ? requestedPlace : 'room')
  const [items, setItems] = useState<HouseItem[]>([
    ...DEFAULT_LAYOUT.map(([kind, x, y]) => ({ id: kind, house_id: 'prueba', kind, place: 'room' as const, x, y })),
    ...PATIO_LAYOUT.map(([kind, x, y]) => ({ id: kind, house_id: 'prueba', kind, place: 'patio' as const, x, y })),
    ...(params.has('rooms') ? ROOM_DOORS : []).map(([kind, x, y]) => ({ id: kind, house_id: 'prueba', kind, place: 'room' as const, x, y })),
    ...(params.has('rooms') ? ROOM_FIXTURES : []).map(([room, kind, x, y]) => ({ id: `${room}-${kind}`, house_id: 'prueba', kind, place: room, x, y })),
  ])
  return (
    <main>
      {surprise && (
        <Sorpresa
          onClose={() => {
            setSurprise(false)
            setBurst((count) => count + 1)
          }}
        />
      )}
      <Room
        sala3d={params.has('proto')}
        costume={params.get('costume')}
        halloween={params.has('halloween')}
        celebration={params.has('celebracion')}
        confettiTrigger={burst}
        onMinigames={() => console.log('minijuegos')}
        items={items.filter((item) => item.place === place)}
        waterTrigger={waterTrigger}
        onWaterDone={(slot) => console.log('regado', slot)}
        plots={[
          { slot: 0, unlocked: true, unlock_price: 0, stage: 'empty', waterings: 0, next_water_at: null, withers_at: null },
          { slot: 1, unlocked: params.get('plots') === 'all', unlock_price: 60, stage: (params.get('stage') ?? 'empty') as 'empty', waterings: 0, next_water_at: null, withers_at: null },
          { slot: 2, unlocked: params.get('plots') === 'all', unlock_price: 120, stage: 'empty', waterings: 0, next_water_at: null, withers_at: null },
        ]}
        onPlotTap={(slot) => console.log('bancal', slot)}
        onFeedRequest={() => console.log('comer')}
        feedTrigger={0}
        place={place}
        onTravel={setPlace}
        style={{ wall, floor }}
        editing={editing}
        onMoveItem={(itemId, x, y) =>
          setItems((current) => current.map((item) => (item.id === itemId ? { ...item, x, y } : item)))
        }
        stats={{ satiety: 80, happiness: 80, energy: 80 }}
        canSend
        windowName={windowName}
        sleeping={sleeping}
        onBlockedTap={() => console.log('bloqueado')}
        onAction={(action) => console.log('acción', action)}
        onSend={() => console.log('enviar')}
      />
    </main>
  )
}

createRoot(document.getElementById('root')!).render(<Preview />)
