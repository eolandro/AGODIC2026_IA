import json
import math
from pathlib import Path
from PIL import Image

CARPETA_DATOS = Path.cwd() / "data"
RUTA_CAPTURA = CARPETA_DATOS / "captura_tablero.png"
RUTA_MATRIZ = CARPETA_DATOS / "estado_tablero.json"
DIMENSION = 18

RGB_REFERENCIA = {
    "rojo":     (230, 63, 54),
    "azul":     (104, 143, 232),
    "verde":    (78, 162, 74),
    "amarillo": (255, 211, 78),
    "naranja":  (255, 138, 56),
    "morado":   (153, 102, 204),
}


def identificar_tonalidad(rgb_muestra):
    r, g, b = rgb_muestra
    color_ganador = "rojo"
    distancia_min = float("inf")

    for nombre, (cr, cg, cb) in RGB_REFERENCIA.items():
        dist = math.sqrt((r - cr) ** 2 + (g - cg) ** 2 + (b - cb) ** 2)
        if dist < distancia_min:
            distancia_min = dist
            color_ganador = nombre

    return color_ganador


def extraer_matriz_tablero():
    img = Image.open(RUTA_CAPTURA).convert("RGB")
    ancho, alto = img.size
    paso_x = ancho / DIMENSION
    paso_y = alto / DIMENSION

    cuadricula = []
    for fila in range(DIMENSION):
        fila_actual = []
        for col in range(DIMENSION):
            cx = int((col + 0.5) * paso_x)
            cy = int((fila + 0.5) * paso_y)

            # Promedio de una micro-rejilla 3x3 alrededor del centro
            pixeles = [
                img.getpixel((cx + dx, cy + dy))
                for dx in (-1, 0, 1)
                for dy in (-1, 0, 1)
            ]
            rgb_medio = tuple(sum(p[i] for p in pixeles) / len(pixeles) for i in range(3))
            fila_actual.append(identificar_tonalidad(rgb_medio))

        cuadricula.append(fila_actual)

    with open(RUTA_MATRIZ, "w", encoding="utf-8") as f:
        json.dump(cuadricula, f, indent=4)

    return cuadricula