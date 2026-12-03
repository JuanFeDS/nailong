"""Sprites del regalo y de los tres minijuegos de la presentación de tesis.

Uso:
    python tools/sprites/juegos_tesis.py -o public/rooms/tesis
    python tools/sprites/juegos_tesis.py -o public/rooms/tesis --lamina vista.png
"""

import argparse
from pathlib import Path

from PIL import Image

from pincel import Lienzo

HUESO = ("#fffbea", "#e6d9b4", "#b8a67c")
PIEL = "#f6c9a0"


def regalo() -> Image.Image:
    """Caja de regalo coral con cinta amarilla y moño."""
    lienzo = Lienzo(40, 40)
    lienzo.rect(3, 14, 36, 38, "#ff6f91")
    lienzo.rect(3, 14, 36, 18, "#ff9ab0")
    lienzo.rect(3, 33, 36, 38, "#d84a70")
    lienzo.rect(17, 14, 22, 38, "#ffc94a")
    lienzo.rect(1, 10, 38, 17, "#ff8aa5")
    lienzo.rect(1, 10, 38, 12, "#ffb0c4")
    lienzo.rect(17, 10, 22, 17, "#ffc94a")
    lienzo.elipse(7, 1, 19, 10, "#ffc94a")
    lienzo.elipse(21, 1, 33, 10, "#ffc94a")
    lienzo.elipse(11, 3, 15, 7, "#ff8aa5")
    lienzo.elipse(25, 3, 29, 7, "#ff8aa5")
    lienzo.rect(17, 4, 22, 10, "#e0a020")
    return lienzo.terminar()


def bombilla() -> Image.Image:
    """Bombilla encendida: la idea brillante."""
    lienzo = Lienzo(18, 26)
    lienzo.elipse(2, 1, 15, 15, "#ffe66a")
    lienzo.rect(5, 12, 12, 18, "#ffe66a")
    lienzo.elipse(5, 4, 8, 8, "#fffbc0")
    lienzo.rect(5, 19, 12, 21, "#9aa4b8")
    lienzo.rect(6, 22, 11, 24, "#6c7690")
    lienzo.linea([(7, 8), (9, 12), (11, 8)], "#e0a020")
    return lienzo.terminar()


def tachon() -> Image.Image:
    """Hoja con una equis roja de corrección."""
    lienzo = Lienzo(26, 28)
    lienzo.rect(2, 1, 23, 26, "#fffdf2")
    lienzo.rect(2, 21, 23, 26, "#e6e0cc")
    for y0 in (5, 9, 13):
        lienzo.rect(5, y0, 20, y0, "#b8c0d0")
    lienzo.linea([(5, 4), (21, 22)], "#e8384f", 3)
    lienzo.linea([(21, 4), (5, 22)], "#e8384f", 3)
    return lienzo.terminar()


def nervio() -> Image.Image:
    """Nervio nervioso: bolita amarilla erizada con cara de susto."""
    lienzo = Lienzo(36, 38)
    puntas = [(18, 0), (22, 8), (31, 3), (28, 12), (36, 16), (28, 20), (34, 30), (24, 27), (22, 37), (18, 29), (12, 37), (11, 27), (2, 30), (8, 20), (0, 16), (8, 12), (5, 3), (14, 8)]
    lienzo.poligono(puntas, "#ffd84a")
    lienzo.elipse(7, 8, 28, 29, "#ffe66a")
    lienzo.elipse(11, 12, 16, 19, "#ffffff")
    lienzo.elipse(20, 12, 25, 19, "#ffffff")
    lienzo.rect(13, 15, 14, 18, "#2b2b3c")
    lienzo.rect(22, 15, 23, 18, "#2b2b3c")
    lienzo.linea([(11, 24), (14, 22), (17, 25), (20, 22), (23, 25)], "#8a4a2a", 1)
    lienzo.rect(26, 10, 27, 13, "#73eff7")
    return lienzo.terminar()


def jurado() -> Image.Image:
    """Jurado serio con lentes y una carpeta."""
    lienzo = Lienzo(30, 44)
    lienzo.elipse(7, 1, 22, 15, "#c8c8d0")
    lienzo.elipse(8, 4, 21, 17, PIEL)
    lienzo.rect(9, 8, 13, 10, "#ffffff")
    lienzo.rect(16, 8, 20, 10, "#ffffff")
    lienzo.rect(10, 9, 11, 10, "#2b2b3c")
    lienzo.rect(18, 9, 19, 10, "#2b2b3c")
    lienzo.linea([(8, 8), (21, 8)], "#2b2b3c", 1)
    lienzo.rect(12, 13, 17, 13, "#a05a3a")
    lienzo.redondo(4, 18, 25, 43, 4, "#2b3a5c")
    lienzo.poligono([(11, 18), (18, 18), (14, 28)], "#ffffff")
    lienzo.poligono([(13, 20), (16, 20), (15, 31)], "#e8384f")
    lienzo.rect(18, 26, 28, 38, "#ffc94a")
    lienzo.rect(20, 29, 26, 29, "#b8862a")
    lienzo.rect(20, 32, 26, 32, "#b8862a")
    return lienzo.terminar()


def atril() -> Image.Image:
    """Atril de madera para exponer."""
    lienzo = Lienzo(36, 46)
    lienzo.poligono([(2, 4), (34, 4), (30, 14), (6, 14)], "#c88a52")
    lienzo.rect(2, 2, 34, 5, "#e6b078")
    lienzo.rect(7, 14, 29, 42, "#a0683d")
    lienzo.rect(7, 14, 10, 42, "#c88a52")
    lienzo.rect(3, 42, 33, 45, "#7a4a2a")
    lienzo.elipse(14, 22, 22, 30, "#ffc94a")
    return lienzo.terminar()


def hueso() -> Image.Image:
    """Hueso largo en diagonal."""
    claro, medio, oscuro = HUESO
    lienzo = Lienzo(34, 34)
    lienzo.linea([(8, 26), (26, 8)], medio, 7)
    lienzo.linea([(8, 26), (26, 8)], claro, 4)
    for x, y in ((5, 22), (10, 28), (22, 4), (28, 10)):
        lienzo.elipse(x - 4, y - 4, x + 4, y + 4, claro)
    for x, y in ((5, 22), (28, 10)):
        lienzo.elipse(x - 1, y - 1, x + 1, y + 1, oscuro)
    return lienzo.terminar()


def craneo() -> Image.Image:
    """Cráneo de anatomía."""
    claro, medio, oscuro = HUESO
    lienzo = Lienzo(34, 36)
    lienzo.elipse(3, 2, 30, 24, claro)
    lienzo.rect(9, 20, 24, 31, claro)
    lienzo.rect(24, 14, 29, 30, medio)
    lienzo.elipse(7, 11, 14, 19, "#3a2a2a")
    lienzo.elipse(19, 11, 26, 19, "#3a2a2a")
    lienzo.poligono([(15, 21), (18, 21), (16, 25)], oscuro)
    for x in (11, 14, 17, 20):
        lienzo.rect(x, 27, x, 30, oscuro)
    return lienzo.terminar()


def corazon() -> Image.Image:
    """Corazón rojo."""
    lienzo = Lienzo(34, 32)
    lienzo.elipse(2, 2, 18, 18, "#ff4f6d")
    lienzo.elipse(15, 2, 31, 18, "#ff4f6d")
    lienzo.poligono([(3, 13), (30, 13), (16, 30)], "#ff4f6d")
    lienzo.elipse(6, 5, 11, 10, "#ffc0cc")
    lienzo.poligono([(20, 18), (29, 14), (16, 30)], "#c4284a")
    return lienzo.terminar()


def estetoscopio_juego() -> Image.Image:
    """Estetoscopio grande para la memoria."""
    lienzo = Lienzo(34, 38)
    lienzo.linea([(6, 3), (7, 15), (17, 22)], "#2b2b3c", 3)
    lienzo.linea([(28, 3), (27, 15), (17, 22)], "#2b2b3c", 3)
    lienzo.linea([(17, 22), (17, 29)], "#2b2b3c", 3)
    lienzo.elipse(4, 1, 8, 6, "#9aa4b8")
    lienzo.elipse(26, 1, 30, 6, "#9aa4b8")
    lienzo.elipse(9, 28, 25, 37, "#c8d0e0")
    lienzo.elipse(12, 30, 22, 36, "#8a94ac")
    return lienzo.terminar()


OBJETOS = {
    "regalo": regalo,
    "bombilla": bombilla,
    "tachon": tachon,
    "nervio": nervio,
    "jurado": jurado,
    "atril": atril,
    "hueso": hueso,
    "craneo": craneo,
    "corazon": corazon,
    "estetoscopio": estetoscopio_juego,
}


def armar_lamina(sprites: dict[str, Image.Image]) -> Image.Image:
    """Pone todos los sprites en fila, ampliados, para revisarlos de un vistazo."""
    ancho = sum(sprite.width for sprite in sprites.values()) + 8 * (len(sprites) + 1)
    alto = max(sprite.height for sprite in sprites.values()) + 16
    lamina = Image.new("RGBA", (ancho, alto), (60, 70, 90, 255))
    posicion_x = 8
    for sprite in sprites.values():
        lamina.alpha_composite(sprite, (posicion_x, alto - 8 - sprite.height))
        posicion_x += sprite.width + 8
    return lamina.resize((ancho * 4, alto * 4), Image.NEAREST)


def main():
    """Genera los sprites y, si se pide, una lámina de revisión."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--salida", type=Path, required=True)
    parser.add_argument("--lamina", type=Path)
    argumentos = parser.parse_args()
    sprites = {nombre: dibujar() for nombre, dibujar in OBJETOS.items()}
    argumentos.salida.mkdir(parents=True, exist_ok=True)
    for nombre, sprite in sprites.items():
        sprite.save(argumentos.salida / f"{nombre}.png")
    if argumentos.lamina:
        armar_lamina(sprites).save(argumentos.lamina)


if __name__ == "__main__":
    main()
