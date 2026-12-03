import type { Level } from '../lib/minigames'
import { playSfx } from '../lib/sound'
import { drawAuditorium } from './auditorioScene'
import { BAD, burst, createFx, type Fx, GOOD, popup, vibrate } from './gameFx'
import type { GameSpec } from './MinigameCanvas'

const WIDTH = 360
const HEIGHT = 480
const GROUND_TOP = 440
const FLIP_SPEED = 7
const MISMATCH_SECONDS = 0.7
const NEXT_BOARD_SECONDS = 0.7
const BOARD_TOP = 92

const SPRITES = ['hueso', 'craneo', 'corazon', 'estetoscopio', 'bombilla', 'nervio', 'jurado', 'regalo', 'atril', 'tachon'].map((name) => `rooms/tesis/${name}.png`)
const COLORS = ['#ff6f91', '#ffd84a', '#5fd3c8', '#8f7bff', '#7bd957']

const LAYOUTS: Record<Level, { columns: number; rows: number; width: number; height: number; gap: number }> = {
  1: { columns: 3, rows: 4, width: 90, height: 80, gap: 10 },
  2: { columns: 4, rows: 4, width: 72, height: 82, gap: 8 },
  3: { columns: 4, rows: 5, width: 72, height: 66, gap: 8 },
}

interface Card {
  sprite: string
  x: number
  y: number
  width: number
  height: number
  face: number
  up: boolean
  matched: boolean
}

interface State {
  cards: Card[]
  first: number | null
  lockedUntil: number
  pending: [number, number] | null
  nextBoardAt: number | null
  score: number
  fx: Fx
}

const ready = (image: HTMLImageElement | undefined): image is HTMLImageElement => !!image && image.complete && image.naturalWidth > 0

const shuffle = <Item>(items: Item[]): Item[] => {
  const result = [...items]
  for (let index = result.length - 1; index > 0; index -= 1) {
    const other = Math.floor(Math.random() * (index + 1))
    ;[result[index], result[other]] = [result[other], result[index]]
  }
  return result
}

const dealBoard = (level: Level): Card[] => {
  const layout = LAYOUTS[level]
  const pairs = (layout.columns * layout.rows) / 2
  const sprites = shuffle(shuffle(SPRITES).slice(0, pairs).flatMap((sprite) => [sprite, sprite]))
  const left = (WIDTH - (layout.columns * layout.width + (layout.columns - 1) * layout.gap)) / 2
  return sprites.map((sprite, index) => ({
    sprite,
    x: left + (index % layout.columns) * (layout.width + layout.gap),
    y: BOARD_TOP + Math.floor(index / layout.columns) * (layout.height + layout.gap),
    width: layout.width,
    height: layout.height,
    face: 0,
    up: false,
    matched: false,
  }))
}

export const makeParejas = (level: Level): GameSpec<State> => ({
  width: WIDTH,
  height: HEIGHT,
  seconds: 90,
  assets: SPRITES,
  create: () => ({ cards: dealBoard(level), first: null, lockedUntil: 0, pending: null, nextBoardAt: null, score: 0, fx: createFx() }),
  score: (state) => state.score,
  fx: (state) => state.fx,

  update(state, step, pointer, time) {
    for (const card of state.cards) {
      const target = card.up || card.matched ? 1 : 0
      card.face += Math.sign(target - card.face) * Math.min(Math.abs(target - card.face), FLIP_SPEED * step)
    }

    if (state.nextBoardAt !== null) {
      if (time >= state.nextBoardAt) {
        state.cards = dealBoard(level)
        state.nextBoardAt = null
      }
      return
    }

    if (state.pending && time >= state.lockedUntil) {
      for (const index of state.pending) state.cards[index].up = false
      state.pending = null
    }
    if (state.pending) return

    for (const tap of pointer.taps) {
      const index = state.cards.findIndex(
        (card) => !card.matched && !card.up && tap.x >= card.x && tap.x <= card.x + card.width && tap.y >= card.y && tap.y <= card.y + card.height,
      )
      if (index < 0) continue
      state.cards[index].up = true
      vibrate(8)
      if (state.first === null) {
        state.first = index
        continue
      }
      const firstIndex = state.first
      state.first = null
      const first = state.cards[firstIndex]
      const second = state.cards[index]
      if (first.sprite === second.sprite) {
        first.matched = true
        second.matched = true
        state.score += 1
        const x = (first.x + second.x + second.width) / 2
        const y = (first.y + second.y + second.height) / 2
        popup(state.fx, x, y, '+1', time, GOOD)
        burst(state.fx, first.x + first.width / 2, first.y + first.height / 2, COLORS, time, 8)
        burst(state.fx, second.x + second.width / 2, second.y + second.height / 2, COLORS, time, 8)
        playSfx('hit')
        if (state.cards.every((card) => card.matched)) {
          popup(state.fx, WIDTH / 2, 76, '¡Tablero completo!', time, '#ff6f91')
          playSfx('combo')
          state.nextBoardAt = time + NEXT_BOARD_SECONDS
        }
      } else {
        state.pending = [firstIndex, index]
        state.lockedUntil = time + MISMATCH_SECONDS
        burst(state.fx, second.x + second.width / 2, second.y + second.height / 2, [BAD], time, 4)
        playSfx('miss')
      }
      break
    }
  },

  draw(context, state, images, time) {
    drawAuditorium(context, WIDTH, HEIGHT, GROUND_TOP, time)

    for (const card of state.cards) {
      const scaleX = Math.abs(card.face * 2 - 1)
      const showFront = card.face >= 0.5
      context.save()
      context.translate(card.x + card.width / 2, card.y + card.height / 2)
      context.scale(Math.max(scaleX, 0.04), 1)
      const left = -card.width / 2
      const top = -card.height / 2
      if (showFront) {
        context.fillStyle = card.matched ? '#d8f5c8' : '#fffdf2'
        context.fillRect(left, top, card.width, card.height)
        context.fillStyle = card.matched ? '#7bd957' : '#9aa4b8'
        context.fillRect(left, top, card.width, 3)
        context.fillRect(left, top + card.height - 3, card.width, 3)
        const image = images[card.sprite]
        if (ready(image)) {
          const scale = Math.max(1, Math.floor(Math.min((card.width - 16) / image.naturalWidth, (card.height - 16) / image.naturalHeight)))
          context.imageSmoothingEnabled = false
          context.drawImage(image, -(image.naturalWidth * scale) / 2, -(image.naturalHeight * scale) / 2, image.naturalWidth * scale, image.naturalHeight * scale)
        }
      } else {
        context.fillStyle = '#ff6f91'
        context.fillRect(left, top, card.width, card.height)
        context.fillStyle = '#ffc94a'
        context.fillRect(left + 4, top + 4, card.width - 8, 3)
        context.fillRect(left + 4, top + card.height - 7, card.width - 8, 3)
        context.fillStyle = '#fffdf2'
        context.fillRect(-3, -9, 6, 18)
        context.fillRect(-9, -3, 18, 6)
      }
      context.restore()
    }
  },
})
