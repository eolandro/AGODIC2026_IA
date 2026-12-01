import json
import sys
from pathlib import Path

INTENTOS_POSITIVO = 3     # un positivo se confirma con 3 intentos en total
UMBRAL_DECISION = 0.50    # probabilidad a partir de la cual Boom se detiene
COLUMNAS = 10             # ancho del tablero al imprimirlo
CAMPOS = ("casillas", "bombas", "desactivadores",
          "sensibilidad", "falso_positivo", "lecturas")


# --------------------------------------------------------------------------
# R010: Leer tablero desde archivo
# --------------------------------------------------------------------------
def leer_tablero(ruta):
    ruta = Path(ruta)
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    with open(ruta, "r", encoding="utf-8") as archivo:
        tablero = json.load(archivo)

    faltan = [c for c in CAMPOS if c not in tablero]
    if faltan:
        raise ValueError(f"Faltan campos en el tablero: {', '.join(faltan)}")

    total = tablero["casillas"]
    if total <= 0:
        raise ValueError("'casillas' debe ser mayor que 0.")
    for nombre in ("bombas", "desactivadores"):
        for c in tablero[nombre]:
            if not 1 <= c <= total:
                raise ValueError(f"{nombre}: casilla {c} fuera del tablero.")
    for nombre in ("sensibilidad", "falso_positivo"):
        if not 0 <= tablero[nombre] <= 1:
            raise ValueError(f"'{nombre}' debe estar entre 0 y 1.")

    lecturas = {int(k): str(v).lower() for k, v in tablero["lecturas"].items()}
    for c, v in lecturas.items():
        if v not in ("positivo", "negativo"):
            raise ValueError(f"Lectura inválida en casilla {c}: '{v}'.")
        if c not in tablero["desactivadores"]:
            raise ValueError(f"La casilla {c} tiene lectura pero no detector.")
    tablero["lecturas"] = lecturas
    return tablero


# --------------------------------------------------------------------------
# Bayes
# --------------------------------------------------------------------------
def bayes(prior, sensibilidad, falso_positivo, positivo=True):
    if positivo:
        p_bomba, p_libre = sensibilidad, falso_positivo
    else:
        p_bomba, p_libre = 1 - sensibilidad, 1 - falso_positivo

    numerador = p_bomba * prior
    denominador = numerador + p_libre * (1 - prior)
    return 0.0 if denominador == 0 else numerador / denominador


def decision(probabilidad):
    if probabilidad >= UMBRAL_DECISION:
        return "ALTO: probable bomba, Boom NO avanza por esta zona"
    return "AVANZAR: riesgo bajo, Boom continúa"


# --------------------------------------------------------------------------
# Presentación del tablero
# --------------------------------------------------------------------------
def imprimir_tablero(tablero):
    total = tablero["casillas"]
    bombas = set(tablero["bombas"])
    lecturas = tablero["lecturas"]
    detectores = set(tablero["desactivadores"])

    def simbolo(c):
        if c in bombas:
            return "BOMBA"
        if c in detectores:
            return "D(+)" if lecturas.get(c) == "positivo" else "D(-)"
        return "."

    print("\n=== TABLERO ===")
    ancho = 7
    linea = "+" + ("-" * ancho + "+") * COLUMNAS
    for inicio in range(1, total + 1, COLUMNAS):
        print(linea)
        fila = range(inicio, min(inicio + COLUMNAS, total + 1))
        print("|" + "|".join(f"{c:^{ancho}}" for c in fila) + "|")
        print("|" + "|".join(f"{simbolo(c):^{ancho}}" for c in fila) + "|")
    print(linea)
    print("Leyenda: BOMBA = bomba | D(+) = detector positivo | "
          "D(-) = detector negativo | . = casilla libre")


# --------------------------------------------------------------------------
# R011: Probabilidad de Bayes por detector positivo
# --------------------------------------------------------------------------
def analizar_detector(casilla, lectura, prior, sens, fp):
    if lectura == "negativo":
        return [bayes(prior, sens, fp, positivo=False)]

    historial, actual = [], prior
    for _ in range(INTENTOS_POSITIVO):
        actual = bayes(actual, sens, fp, positivo=True)
        historial.append(actual)
    return historial


def analizar_lecturas(tablero):
    total = tablero["casillas"]
    sens = tablero["sensibilidad"]
    fp = tablero["falso_positivo"]
    prior = len(tablero["bombas"]) / total

    print("=== BOOM_BAY ===")
    print(f"Casillas: {total}")
    print(f"Bombas: {len(tablero['bombas'])}")
    print(f"Desactivadores: {len(tablero['desactivadores'])}")
    print(f"Sensibilidad P(+|bomba): {sens:.0%} | "
          f"Falso positivo P(+|sin bomba): {fp:.0%}")
    print(f"Probabilidad inicial de bomba (prior): {prior * 100:.2f}%")

    imprimir_tablero(tablero)

    print("\n=== RECORRIDO DE BOOM ===")
    resumen = []
    for casilla in range(1, total + 1):
        if casilla not in tablero["desactivadores"]:
            continue

        lectura = tablero["lecturas"].get(casilla)
        print(f"\nBoom llegó al detector de la casilla {casilla}")
        if lectura is None:
            print("  No hay lectura registrada.")
            continue

        historial = analizar_detector(casilla, lectura, prior, sens, fp)
        print(f"  Lectura: {lectura.upper()}")

        if lectura == "positivo":                      # R011
            anterior = prior
            for n, p in enumerate(historial, start=1):
                print(f"  Intento {n}: P(bomba) = {anterior * 100:6.2f}% "
                      f"-> {p * 100:6.2f}%")
                anterior = p
            print(f"  Bayes (detector positivo, casilla {casilla}): "
                  f"{historial[-1] * 100:.2f}%")
        else:
            print(f"  P(bomba | negativo) = {historial[-1] * 100:.2f}% "
                  f"(baja desde {prior * 100:.2f}%)")

        final = historial[-1]
        print(f"  Decisión: {decision(final)}")
        resumen.append((casilla, lectura, final))

    print("\n=== RESUMEN ===")
    print(f"{'Casilla':>8} | {'Lectura':<9} | {'P(bomba)':>9} | Decisión")
    print("-" * 60)
    for casilla, lectura, p in resumen:
        corto = "ALTO" if p >= UMBRAL_DECISION else "AVANZAR"
        print(f"{casilla:>8} | {lectura:<9} | {p * 100:>8.2f}% | {corto}")


def main():
    if len(sys.argv) > 1:
        ruta = Path(sys.argv[1])
    else:
        ruta = Path(__file__).resolve().parent / "tablero.json"
    try:
        tablero = leer_tablero(ruta)          # R010
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Error al leer el tablero: {error}")
        sys.exit(1)
    analizar_lecturas(tablero)                # R011


if __name__ == "__main__":
    main()
