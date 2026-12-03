export const COSTUMES = [
  { id: 'calabaza', label: 'Calabaza' },
  { id: 'fantasma', label: 'Fantasma' },
  { id: 'bruja', label: 'Bruja' },
  { id: 'murcielago', label: 'Murciélago' },
  { id: 'vampiro', label: 'Vampiro' },
  { id: 'spiderman', label: 'Hombre Araña' },
  { id: 'pollito', label: 'Pollito' },
  { id: 'elegante', label: 'Elegante' },
] as const

const STORAGE_KEY = 'nailong-costume'

export function loadCostume(celebration = false): string | null {
  const fallback = celebration ? 'elegante' : null
  try {
    const saved = localStorage.getItem(STORAGE_KEY)
    if (saved === 'none') return null
    return COSTUMES.some((costume) => costume.id === saved) ? saved : fallback
  } catch {
    return fallback
  }
}

export function saveCostume(id: string | null) {
  try {
    if (id) localStorage.setItem(STORAGE_KEY, id)
    else localStorage.setItem(STORAGE_KEY, 'none')
  } catch {
    // Sin almacenamiento el disfraz solo dura la sesión.
  }
}
