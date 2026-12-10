import json
import time
from pathlib import Path
from control_windows import posicion_cursor, captura_pantalla

CARPETA_BASE = Path.cwd()
CARPETA_DATOS = CARPETA_BASE / "data"
RUTA_CONFIG = CARPETA_DATOS / "config_juego.json"
RUTA_CAPTURA = CARPETA_DATOS / "captura_tablero.png"

PALETA_BOTONES = ["rojo", "azul", "verde", "amarillo", "naranja", "morado"]


def obtener_area_tablero():
    input("1) Mueve el puntero (SIN DAR CLIC) a la ESQUINA SUPERIOR IZQUIERDA del tablero y presiona ENTER...")
    x_ini, y_ini = posicion_cursor()
    print(f"   -> Guardado: ({x_ini}, {y_ini})")

    input("2) Mueve el puntero (SIN DAR CLIC) a la ESQUINA INFERIOR DERECHA del tablero y presiona ENTER...")
    x_fin, y_fin = posicion_cursor()
    print(f"   -> Guardado: ({x_fin}, {y_fin})")

    return {
        "x": min(x_ini, x_fin),
        "y": min(y_ini, y_fin),
        "ancho": abs(x_fin - x_ini),
        "alto": abs(y_fin - y_ini),
    }


def obtener_posiciones_colores():
    ubicaciones = {}
    for nombre in PALETA_BOTONES:
        input(f"3) Mueve el puntero (SIN DAR CLIC) sobre el botón '{nombre.upper()}' y presiona ENTER...")
        px, py = posicion_cursor()
        print(f"   -> {nombre}: ({px}, {py})")
        ubicaciones[nombre] = {"x": px, "y": py}
    return ubicaciones


def obtener_punto_fin_partida():
    input("4) Mueve el puntero (SIN DAR CLIC) al CENTRO del tablero (donde sale el popup) y presiona ENTER...")
    px, py = posicion_cursor()
    print(f"   -> Popup: ({px}, {py})")
    return {"x": px, "y": py}


def iniciar_calibracion():
    CARPETA_DATOS.mkdir(exist_ok=True)
    perfil = {
        "area_tablero": obtener_area_tablero(),
        "botones": obtener_posiciones_colores(),
        "punto_popup": obtener_punto_fin_partida(),
    }

    time.sleep(0.5)
    region = perfil["area_tablero"]
    muestra = captura_pantalla(region=(region["x"], region["y"], region["ancho"], region["alto"]))
    muestra.save(RUTA_CAPTURA)

    with open(RUTA_CONFIG, "w", encoding="utf-8") as f:
        json.dump(perfil, f, indent=4)

    print(f"\n[OK] Perfil guardado en {RUTA_CONFIG}")


if __name__ == "__main__":
    iniciar_calibracion()