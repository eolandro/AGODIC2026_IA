import json
import time
from pathlib import Path
from control_windows import tocar_boton_telefono, captura_pantalla

from analizar import extraer_matriz_tablero, RUTA_CAPTURA
from jugar import seleccionar_jugada_optima, medir_region_conectada

RUTA_CONFIG = Path.cwd() / "data" / "config_juego.json"
LIMITE_MOVIMIENTOS = 31


def leer_perfil():
    with open(RUTA_CONFIG, "r", encoding="utf-8") as f:
        return json.load(f)


def tomar_recorte(area):
    img = captura_pantalla(region=(area["x"], area["y"], area["ancho"], area["alto"]))
    img.save(RUTA_CAPTURA)
    return img


def cartel_visible_en_tablero(img_tablero):
    """Detecta el recuadro blanco del popup en el centro del tablero."""
    w, h = img_tablero.size
    cx, cy = w // 2, h // 2
    puntos_claros = 0

    for dx in (-40, -20, 0, 20, 40):
        for dy in (-20, 0, 20):
            r, g, b = img_tablero.getpixel((cx + dx, cy + dy))[:3]
            if r > 210 and g > 210 and b > 210:
                puntos_claros += 1

    return puntos_claros >= 5


def es_victoria_real(img_tablero, matriz):
    """
    Confirma victoria real verificando las 4 esquinas exteriores del tablero
    (que nunca quedan cubiertas por el popup). Como los 6 colores del juego
    mantienen su tono proporcional incluso con el sombreado del popup,
    si las 4 esquinas coinciden en color el tablero está 100% unificado.
    """
    c1 = matriz[0][0]
    esquinas_iguales = (
        matriz[0][-1] == c1
        and matriz[-1][0] == c1
        and matriz[-1][-1] == c1
    )

    # Doble verificación: en Game Over existe el botón gris izquierdo "VOLVER A JUGAR"
    # (R,G,B ~ 214), mientras que en Victoria esa zona izquierda es fondo blanco (> 245).
    w, h = img_tablero.size
    cx, cy = w // 2, h // 2
    tiene_boton_volver = False
    for dy in range(10, 45, 5):
        r, g, b = img_tablero.getpixel((cx - 50, cy + dy))[:3]
        if 195 <= r <= 230 and 195 <= g <= 230 and 195 <= b <= 230:
            tiene_boton_volver = True
            break

    return esquinas_iguales and not tiene_boton_volver


def ejecutar_partida(perfil, num_partida):
    print(f"\n--- PARTIDA #{num_partida} ---")
    area = perfil["area_tablero"]
    ultimo_progreso = 0

    for paso in range(1, LIMITE_MOVIMIENTOS + 1):
        img = tomar_recorte(area)
        matriz = extraer_matriz_tablero()

        # 1) Si ya apareció el cartel emergente sobre el tablero, detener y clasificar
        if paso > 1 and cartel_visible_en_tablero(img):
            if es_victoria_real(img, matriz):
                print(f"[GANADA] Victoria confirmada en {paso - 1} movimientos (324/324).")
                return True
            print(f"[PERDIDA] Game Over detectado en el paso {paso - 1} ({ultimo_progreso}/324 casillas).")
            return False

        celdas_unificadas, _, _ = medir_region_conectada(matriz)
        ultimo_progreso = celdas_unificadas

        # 2) Si el tablero ya estaba terminado antes de iniciar, esperar a NUEVO JUEGO
        if paso == 1 and celdas_unificadas == 324:
            print("[AVISO] El tablero sigue lleno. Toca NUEVO JUEGO en el teléfono...")
            while True:
                time.sleep(0.5)
                img = tomar_recorte(area)
                matriz = extraer_matriz_tablero()
                if not cartel_visible_en_tablero(img):
                    celdas_unificadas, _, _ = medir_region_conectada(matriz)
                    if celdas_unificadas < 324:
                        ultimo_progreso = celdas_unificadas
                        break

        # 3) Si ya unificó las 324 casillas sin cartel aún, esperar medio segundo al popup
        if paso > 1 and celdas_unificadas == 324:
            time.sleep(0.5)
            img_check = tomar_recorte(area)
            matriz_check = extraer_matriz_tablero()
            if es_victoria_real(img_check, matriz_check):
                print(f"[GANADA] Tablero unificado en {paso - 1} movimientos (324/324).")
                return True

        color_elegido = seleccionar_jugada_optima(matriz)
        print(f"Paso {paso:02d}/{LIMITE_MOVIMIENTOS} | Casillas: {celdas_unificadas:3d}/324 | Toque -> {color_elegido.upper()}")

        tocar_boton_telefono(color_elegido)
        time.sleep(0.42)

    # Revisión final tras el movimiento 31
    time.sleep(0.6)
    img_final = tomar_recorte(area)
    matriz_final = extraer_matriz_tablero()
    if cartel_visible_en_tablero(img_final) and es_victoria_real(img_final, matriz_final):
        print("[GANADA] Victoria confirmada en el movimiento 31 (324/324).")
        return True

    print(f"[PERDIDA] Límite alcanzado ({ultimo_progreso}/324 casillas).")
    return False


if __name__ == "__main__":
    perfil_usuario = leer_perfil()
    jugadas = 0
    victorias = 0

    while True:
        jugadas += 1
        if ejecutar_partida(perfil_usuario, jugadas):
            victorias += 1

        porcentaje = (victorias / jugadas) * 100
        print(f"\nResumen de sesión: {victorias}/{jugadas} ganadas ({porcentaje:.1f}% efectividad)")

        seguir = input("\n¿Iniciar otra partida? (Toca NUEVO JUEGO en el teléfono, escribe 's' y presiona ENTER): ").strip().lower()
        if seguir != "s":
            break