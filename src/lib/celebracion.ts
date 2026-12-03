import type { Place } from './house'
import type { Decor } from './halloween'

const FOLDER = 'felicidades'
const balloon = (sprite: string, x: number, y: number, bob: number): Decor => ({ sprite, folder: FOLDER, kind: 'float', x, y, bob })

export const CELEBRATION_DECOR: Record<Place, Decor[]> = {
  bedroom: [],
  kitchen: [],
  bathroom: [],
  playroom: [],
  room: [
    { sprite: 'pancarta', folder: FOLDER, kind: 'top', x: 165, y: 0, depth: 998 },
    { sprite: 'racimo_techo', folder: FOLDER, kind: 'top', x: 0, y: 0, depth: 998 },
    { sprite: 'racimo_techo', folder: FOLDER, kind: 'topRight', x: 640, y: 0, depth: 998 },
    { sprite: 'estetoscopio', folder: FOLDER, kind: 'top', x: 112, y: 38 },
    { sprite: 'esqueleto', folder: FOLDER, kind: 'floor', x: 296, y: 164 },
    { sprite: 'regalo', folder: 'tesis', kind: 'floor', x: 112, y: 340, action: 'gift', bob: 3 },
    { sprite: 'globos_atados', folder: FOLDER, kind: 'floor', x: 596, y: 350 },
    { sprite: 'globos_atados', folder: FOLDER, kind: 'floor', x: 30, y: 268 },
    balloon('globo_estrella', 100, 62, 5),
    balloon('globo_corazon', 484, 96, 6),
    balloon('globo_rosa', 226, 96, 5),
    balloon('globo_verde', 358, 96, 6),
    balloon('globo_rojo', 150, 106, 6),
    balloon('globo_amarillo', 500, 30, 5),
    balloon('globo_turquesa', 596, 112, 7),
    balloon('globo_violeta', 420, 104, 5),
  ],
  patio: [
    { sprite: 'pancarta', folder: FOLDER, kind: 'top', x: 300, y: 0, depth: 998 },
    { sprite: 'guirnalda', folder: FOLDER, kind: 'top', x: 760, y: 4, depth: 998 },
    { sprite: 'globos_atados', folder: FOLDER, kind: 'floor', x: 250, y: 300 },
    { sprite: 'globos_atados', folder: FOLDER, kind: 'floor', x: 860, y: 296 },
    balloon('globo_rojo', 160, 120, 6),
    balloon('globo_violeta', 480, 110, 5),
    balloon('globo_amarillo', 760, 124, 6),
    balloon('globo_turquesa', 1000, 112, 7),
  ],
}

export const SPARKLES: Partial<Record<Place, [number, number][]>> = {
  room: [[170, 24], [322, 30], [470, 22], [118, 96], [250, 100], [404, 96], [506, 100], [30, 30], [610, 30], [570, 300], [40, 240]],
  patio: [[330, 30], [470, 52], [610, 34], [770, 40], [260, 240], [880, 240], [160, 110], [1000, 100]],
}

export const CONFETTI_COLORS = ['#ff6f91', '#ffc94a', '#5fd3c8', '#8f7bff', '#7bd957', '#ffd84a', '#ffffff']
export const BULB_COLORS = ['#ff6f91', '#ffd84a', '#5fd3c8', '#8f7bff', '#7bd957']

const STORAGE_KEY = 'nailong-celebration'

export function isCelebrationSeason(date: Date = new Date()): boolean {
  if (typeof location !== 'undefined' && new URLSearchParams(location.search).has('celebracion')) return true
  return date.getFullYear() === 2026 && date.getMonth() === 11 && date.getDate() >= 3 && date.getDate() <= 6
}

export function loadCelebration(): boolean {
  try {
    return isCelebrationSeason() && localStorage.getItem(STORAGE_KEY) !== 'off'
  } catch {
    return isCelebrationSeason()
  }
}

export function saveCelebration(on: boolean) {
  try {
    if (on) localStorage.removeItem(STORAGE_KEY)
    else localStorage.setItem(STORAGE_KEY, 'off')
  } catch {
    // Sin almacenamiento el ajuste solo dura la sesión.
  }
}
