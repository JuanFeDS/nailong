"""Adornos de la celebración (guirnalda, globos, esqueleto de anatomía) dibujados en código.

Uso:
    python tools/sprites/adornos_felicidades.py -o public/rooms/felicidades
    python tools/sprites/adornos_felicidades.py -o public/rooms/felicidades --lamina vista.png
"""

import argparse
from pathlib import Path

from PIL import Image

from pincel import Lienzo

LETRAS = {
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "I": ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "G": ("01111", "10000", "10000", "10011", "10001", "10001", "01111"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "¡": ("00100", "00000", "00100", "00100", "00100", "00100", "00100"),
}
PALABRA = "FELICIDADES"
BANDERINES = ("#ff6f91", "#ffc94a", "#5fd3c8", "#8f7bff", "#7bd957")
BLANCO = "#fffdf2"
CUERDA = "#a86a3a"
HUESO = ("#fffbea", "#e6d9b4", "#b8a67c")
GLOBOS = {
    "rojo": ("#ff8a8a", "#e8384f", "#a0203a"),
    "amarillo": ("#fff09a", "#ffc94a", "#c88a20"),
    "turquesa": ("#a8f5ee", "#3fc8bc", "#1f8a88"),
    "violeta": ("#c9b8ff", "#8f7bff", "#5a45c0"),
    "rosa": ("#ffd0e0", "#ff6f91", "#c43a64"),
    "verde": ("#d0ffb0", "#7bd957", "#3f9a30"),
}


def guirnalda() -> Image.Image:
    """Cuerda con un banderín por letra que dice FELICIDADES."""
    paso = 14
    ancho = len(PALABRA) * paso + 6
    lienzo = Lienzo(ancho, 40)
    for indice, letra in enumerate(PALABRA):
        x0 = 3 + indice * paso
        caida = round(5 * (1 - ((indice - (len(PALABRA) - 1) / 2) / ((len(PALABRA) - 1) / 2)) ** 2))
        lienzo.rect(x0, caida, x0 + 12, caida + 17, BANDERINES[indice % len(BANDERINES)])
        lienzo.poligono([(x0, caida + 17), (x0 + 12, caida + 17), (x0 + 6, caida + 22)], BANDERINES[indice % len(BANDERINES)])
        for fila, bits in enumerate(LETRAS[letra]):
            for columna, bit in enumerate(bits):
                if bit == "1":
                    lienzo.rect(x0 + 1 + columna * 2, caida + 3 + fila * 2, x0 + 2 + columna * 2, caida + 4 + fila * 2, BLANCO)
        if indice < len(PALABRA) - 1:
            lienzo.linea([(x0 + 12, caida), (x0 + paso, caida)], CUERDA)
    lienzo.linea([(0, 0), (3, 0)], CUERDA)
    lienzo.linea([(ancho - 4, 0), (ancho - 1, 0)], CUERDA)
    return lienzo.terminar()


def globo_suelto(color: str) -> Image.Image:
    """Un globo con su hilo, para flotar en el aire."""
    claro, medio, oscuro = GLOBOS[color]
    lienzo = Lienzo(18, 40)
    lienzo.elipse(1, 1, 16, 21, medio)
    lienzo.elipse(3, 3, 8, 9, claro)
    lienzo.rect(11, 14, 14, 19, oscuro)
    lienzo.poligono([(7, 21), (11, 21), (9, 25)], oscuro)
    lienzo.linea([(9, 25), (8, 30), (10, 35), (9, 39)], "#d8d0c0")
    return lienzo.terminar()


def globos_atados() -> Image.Image:
    """Ramo de tres globos atado a un pesito de regalo."""
    lienzo = Lienzo(46, 78)
    lienzo.linea([(23, 56), (11, 31)], "#d8d0c0")
    lienzo.linea([(23, 56), (23, 28)], "#d8d0c0")
    lienzo.linea([(23, 56), (36, 33)], "#d8d0c0")
    for color, (x0, y0) in (("rojo", (1, 8)), ("amarillo", (14, 0)), ("turquesa", (27, 10))):
        claro, medio, oscuro = GLOBOS[color]
        lienzo.elipse(x0, y0, x0 + 17, y0 + 22, medio)
        lienzo.elipse(x0 + 3, y0 + 3, x0 + 8, y0 + 9, claro)
        lienzo.rect(x0 + 11, y0 + 14, x0 + 15, y0 + 20, oscuro)
        lienzo.poligono([(x0 + 7, y0 + 22), (x0 + 11, y0 + 22), (x0 + 9, y0 + 26)], oscuro)
    lienzo.rect(15, 56, 31, 77, "#ff6f91")
    lienzo.rect(15, 64, 31, 67, "#ffc94a")
    lienzo.rect(21, 56, 25, 77, "#ffc94a")
    lienzo.poligono([(23, 56), (14, 50), (19, 56)], "#ffc94a")
    lienzo.poligono([(23, 56), (32, 50), (27, 56)], "#ffc94a")
    return lienzo.terminar()


def esqueleto() -> Image.Image:
    """Esqueleto de anatomía en su soporte, con un birrete de graduado."""
    claro, medio, oscuro = HUESO
    lienzo = Lienzo(40, 96)
    lienzo.elipse(11, 9, 28, 26, claro)
    lienzo.rect(14, 22, 25, 28, claro)
    lienzo.rect(15, 15, 18, 19, "#3a2a2a")
    lienzo.rect(21, 15, 24, 19, "#3a2a2a")
    lienzo.rect(19, 21, 20, 23, oscuro)
    for x0 in (15, 18, 21, 24):
        lienzo.rect(x0, 25, x0, 27, oscuro)
    lienzo.rect(18, 29, 21, 38, medio)
    lienzo.poligono([(2, 6), (20, 0), (38, 6), (20, 12)], "#2b2b3c")
    lienzo.rect(9, 7, 31, 11, "#2b2b3c")
    lienzo.linea([(34, 7), (35, 20)], "#ffc94a", 1)
    lienzo.rect(34, 20, 36, 23, "#ffc94a")
    for indice in range(4):
        y0 = 33 + indice * 5
        ancho = 9 - (indice // 3)
        lienzo.rect(20 - ancho, y0, 19 + ancho, y0 + 1, claro)
        lienzo.rect(20 - ancho, y0 + 1, 20 - ancho + 1, y0 + 3, medio)
        lienzo.rect(19 + ancho - 1, y0 + 1, 19 + ancho, y0 + 3, medio)
    lienzo.rect(19, 33, 20, 56, medio)
    lienzo.elipse(11, 54, 28, 63, claro)
    lienzo.rect(18, 58, 21, 62, oscuro)
    for lado, x_hombro in ((-1, 10), (1, 29)):
        extremo = x_hombro + lado * 5
        lienzo.linea([(x_hombro, 34), (extremo, 46), (extremo + lado, 58)], claro, 2)
        lienzo.elipse(extremo + lado - 1, 57, extremo + lado + 2, 60, medio)
    for x_pierna in (15, 24):
        lienzo.linea([(x_pierna, 63), (x_pierna, 86)], claro, 2)
        lienzo.elipse(x_pierna - 2, 74, x_pierna + 2, 77, medio)
        lienzo.rect(x_pierna - 2, 85, x_pierna + 2, 87, medio)
    lienzo.rect(4, 88, 35, 91, "#7a4a2a")
    lienzo.rect(2, 91, 37, 95, "#4a2a1a")
    return lienzo.terminar()


def texto(lienzo: Lienzo, cadena: str, x0: int, y0: int, punto: int, color: str, sombra: str | None = None):
    """Escribe una cadena con las letras de 5x7 a `punto` píxeles por punto."""
    avance = 6 * punto
    for indice, letra in enumerate(cadena):
        if letra == " ":
            continue
        for fila, bits in enumerate(LETRAS[letra]):
            for columna, bit in enumerate(bits):
                if bit != "1":
                    continue
                x = x0 + indice * avance + columna * punto
                y = y0 + fila * punto
                if sombra:
                    lienzo.rect(x + 1, y + 1, x + punto, y + punto, sombra)
                lienzo.rect(x, y, x + punto - 1, y + punto - 1, color)


def pancarta() -> Image.Image:
    """Pancarta de tela con el saludo grande, colgada de dos cuerdas."""
    titulo = "FELICIDADES GABI"
    ancho = len(titulo) * 18 + 22
    lienzo = Lienzo(ancho, 84)
    lienzo.linea([(6, 0), (14, 8)], CUERDA, 2)
    lienzo.linea([(ancho - 7, 0), (ancho - 15, 8)], CUERDA, 2)
    lienzo.poligono([(0, 8), (ancho - 1, 8), (ancho - 1, 66), (ancho // 2 + 10, 66), (ancho // 2, 76), (ancho // 2 - 10, 66), (0, 66)], "#ff6f91")
    lienzo.rect(0, 8, ancho - 1, 11, "#ffc94a")
    lienzo.rect(0, 63, ancho // 2 - 11, 66, "#ffc94a")
    lienzo.rect(ancho // 2 + 11, 63, ancho - 1, 66, "#ffc94a")
    texto(lienzo, titulo, 11, 17, 3, BLANCO, "#7a2040")
    texto(lienzo, "¡TESIS APROBADA!", ancho // 2 - 9 * 6 * 2 + 4, 45, 2, "#ffe58a")
    return lienzo.terminar()


def racimo_techo() -> Image.Image:
    """Seis globos pegados al techo con sus hilos colgando; se espeja para el otro lado."""
    lienzo = Lienzo(72, 80)
    posiciones = (("rojo", 0, 0), ("amarillo", 17, 0), ("turquesa", 34, 0), ("violeta", 51, 0), ("rosa", 8, 14), ("verde", 28, 15), ("rojo", 44, 14))
    for color, x0, y0 in posiciones:
        claro, medio, oscuro = GLOBOS[color]
        lienzo.elipse(x0, y0, x0 + 17, y0 + 22, medio)
        lienzo.elipse(x0 + 3, y0 + 3, x0 + 8, y0 + 9, claro)
        lienzo.rect(x0 + 11, y0 + 14, x0 + 15, y0 + 20, oscuro)
        lienzo.poligono([(x0 + 7, y0 + 22), (x0 + 11, y0 + 22), (x0 + 9, y0 + 26)], oscuro)
        lienzo.linea([(x0 + 9, y0 + 26), (30 + (x0 % 11), 56), (28 + (x0 % 7), 78)], "#d8d0c0")
    lienzo.poligono([(24, 54), (38, 54), (31, 60)], "#ffc94a")
    return lienzo.terminar()


def globo_estrella() -> Image.Image:
    """Globo metálico dorado en forma de estrella."""
    lienzo = Lienzo(40, 68)
    lienzo.poligono([(20, 1), (25, 14), (39, 14), (28, 23), (32, 37), (20, 29), (8, 37), (12, 23), (1, 14), (15, 14)], "#ffd84a")
    lienzo.poligono([(20, 4), (23, 14), (14, 15)], "#fff6b8")
    lienzo.poligono([(28, 23), (32, 37), (20, 29)], "#e0a838")
    lienzo.linea([(20, 36), (18, 48), (21, 58), (20, 67)], "#d8d0c0")
    return lienzo.terminar()


def globo_corazon() -> Image.Image:
    """Globo metálico rojo en forma de corazón."""
    lienzo = Lienzo(40, 68)
    lienzo.elipse(1, 3, 21, 23, "#ff4f6d")
    lienzo.elipse(18, 3, 38, 23, "#ff4f6d")
    lienzo.poligono([(2, 17), (37, 17), (20, 38)], "#ff4f6d")
    lienzo.elipse(5, 6, 11, 12, "#ffc0cc")
    lienzo.poligono([(24, 22), (36, 18), (20, 38)], "#c4284a")
    lienzo.linea([(20, 38), (22, 49), (19, 58), (20, 67)], "#d8d0c0")
    return lienzo.terminar()


def estetoscopio() -> Image.Image:
    """Estetoscopio colgado de un clavo, para la pared."""
    lienzo = Lienzo(24, 36)
    lienzo.rect(11, 0, 12, 2, "#9aa4b8")
    lienzo.linea([(3, 4), (4, 14), (11, 20)], "#2b2b3c", 2)
    lienzo.linea([(20, 4), (19, 14), (12, 20)], "#2b2b3c", 2)
    lienzo.linea([(11, 20), (11, 27)], "#2b2b3c", 2)
    lienzo.elipse(3, 2, 5, 5, "#9aa4b8")
    lienzo.elipse(18, 2, 20, 5, "#9aa4b8")
    lienzo.elipse(6, 26, 17, 35, "#c8d0e0")
    lienzo.elipse(8, 28, 15, 33, "#8a94ac")
    return lienzo.terminar()


def ampliar(sprite: Image.Image) -> Image.Image:
    """Duplica el tamaño del sprite para que se lea desde lejos."""
    return sprite.resize((sprite.width * 2, sprite.height * 2), Image.NEAREST)


OBJETOS = {
    "guirnalda": guirnalda,
    "pancarta": pancarta,
    "racimo_techo": racimo_techo,
    "globo_estrella": globo_estrella,
    "globo_corazon": globo_corazon,
    "globo_rosa": lambda: ampliar(globo_suelto("rosa")),
    "globo_verde": lambda: ampliar(globo_suelto("verde")),
    "globo_rojo": lambda: ampliar(globo_suelto("rojo")),
    "globo_amarillo": lambda: ampliar(globo_suelto("amarillo")),
    "globo_turquesa": lambda: ampliar(globo_suelto("turquesa")),
    "globo_violeta": lambda: ampliar(globo_suelto("violeta")),
    "globos_atados": globos_atados,
    "esqueleto": esqueleto,
    "estetoscopio": estetoscopio,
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
