const WALL = '#1d2a4d'
const WALL_BAND = '#26386a'
const CURTAIN = '#8a1f3a'
const CURTAIN_FOLD = '#a8284a'
const SCREEN = '#f4f1e6'
const SCREEN_EDGE = '#9aa4b8'
const FLOOR = '#6b4326'
const FLOOR_EDGE = '#8a5a34'
const FLOOR_LINE = '#573619'
const LIGHT = '#ffe58a'

export function drawAuditorium(context: CanvasRenderingContext2D, width: number, height: number, groundTop: number, time: number) {
  context.fillStyle = WALL
  context.fillRect(0, 0, width, height)
  context.fillStyle = WALL_BAND
  context.fillRect(0, 30, width, 6)
  context.fillRect(0, groundTop - 60, width, 4)

  context.fillStyle = SCREEN_EDGE
  context.fillRect(54, 50, 252, 156)
  context.fillStyle = SCREEN
  context.fillRect(60, 56, 240, 144)
  context.fillStyle = '#ff6f91'
  context.fillRect(76, 72, 130, 14)
  context.fillStyle = '#b8c0d0'
  for (let line = 0; line < 4; line += 1) context.fillRect(76, 100 + line * 14, 170 - (line % 2) * 40, 6)
  context.fillStyle = '#5fd3c8'
  context.fillRect(224, 128, 56, 56)
  context.fillStyle = '#ffd84a'
  context.fillRect(236, 140, 32, 32)

  context.fillStyle = CURTAIN
  context.fillRect(0, 0, 34, groundTop)
  context.fillRect(width - 34, 0, 34, groundTop)
  context.fillStyle = CURTAIN_FOLD
  for (let fold = 6; fold < 34; fold += 10) {
    context.fillRect(fold, 0, 3, groundTop)
    context.fillRect(width - 34 + fold, 0, 3, groundTop)
  }

  context.fillStyle = LIGHT
  for (let lamp = 0; lamp < 5; lamp += 1) {
    const lit = Math.floor(time * 2 + lamp) % 4 !== 0
    context.globalAlpha = lit ? 1 : 0.45
    context.fillRect(70 + lamp * 56, 14, 14, 6)
  }
  context.globalAlpha = 1

  context.fillStyle = FLOOR
  context.fillRect(0, groundTop, width, height - groundTop)
  context.fillStyle = FLOOR_EDGE
  context.fillRect(0, groundTop, width, 4)
  context.fillStyle = FLOOR_LINE
  for (let y = groundTop + 22; y < height; y += 22) context.fillRect(0, y, width, 2)
}
