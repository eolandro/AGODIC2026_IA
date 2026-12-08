
import json
import heapq
import sys

MOVIMIENTOS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # arriba, abajo, izquierda, derecha

def cargar_tablero(ruta="t_pathfinding.json"):
    """Lee el JSON (lista de filas o {"tablero": [...]}) y devuelve una matriz de str, o None si falla."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
        filas = datos["tablero"] if isinstance(datos, dict) else datos
        tablero = [[str(x) for x in fila] for fila in filas]
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error al cargar '{ruta}': {error}")
        return None

    if not tablero or len({len(fila) for fila in tablero}) != 1:
        print("Error: el tablero esta vacio o sus filas no tienen el mismo largo.")
        return None
    return tablero

def localizar(tablero, simbolo):
    """Primera posicion (fila, columna) donde aparece el simbolo, o None."""
    return next(((f, c) for f, fila in enumerate(tablero)
                 for c, x in enumerate(fila) if x == simbolo), None)

def distancia(a, b):
    """Distancia de Manhattan (heuristica)."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def vecinos(tablero, pos):
    """Casillas contiguas dentro del tablero que no son obstaculo."""
    f, c = pos
    return [(f + df, c + dc) for df, dc in MOVIMIENTOS
            if 0 <= f + df < len(tablero) and 0 <= c + dc < len(tablero[0])
            and tablero[f + df][c + dc] != "X"]

def reconstruir(viene_desde, meta):
    """Sigue los 'viene_desde' hacia atras desde la meta y devuelve el camino de inicio a meta."""
    camino = [meta]
    while camino[-1] in viene_desde:
        camino.append(viene_desde[camino[-1]])
    return camino[::-1]

def a_estrella(tablero, inicio, bomba):
    """Devuelve (camino, pasos), o (None, 0) si no hay camino."""
    costo = {inicio: 0}
    viene_desde = {}
    abierta = [(distancia(inicio, bomba), distancia(inicio, bomba), 0, inicio)]

    while abierta:
        _, _, g, actual = heapq.heappop(abierta)
        if g > costo[actual]:
            continue
        if actual == bomba:
            return reconstruir(viene_desde, bomba), g
        for vecino in vecinos(tablero, actual):
            if g + 1 < costo.get(vecino, float("inf")):
                costo[vecino] = g + 1
                viene_desde[vecino] = actual
                h = distancia(vecino, bomba)
                heapq.heappush(abierta, (g + 1 + h, h, g + 1, vecino))
    return None, 0

def marcar(tablero, camino):
    """Copia del tablero con el camino marcado con '*' (sin tapar a R ni a B)."""
    ruta = set(camino)
    return [["*" if (f, c) in ruta and x not in ("R", "B") else x for c, x in enumerate(fila)]
            for f, fila in enumerate(tablero)]

def imprimir(tablero):
    """Imprime el tablero con numeros de fila y columna."""
    print("\n    " + " ".join(f"{c:>2}" for c in range(len(tablero[0]))))
    print("\n".join(f"{f:>2}  " + " ".join(f"{x:>2}" for x in fila) for f, fila in enumerate(tablero)))
    print()

def main(ruta="t_pathfinding.json"):
    print("\n-------- R008 Pathfinding ----------")
    tablero = cargar_tablero(ruta)
    if tablero is None:
        return

    inicio, bomba = localizar(tablero, "R"), localizar(tablero, "B")
    if inicio is None or bomba is None:
        print("El tablero necesita una 'R' (robot) y una 'B' (bomba).")
        return
    print(f"Robot (R) en {inicio} | Bomba (B) en {bomba}")
    camino, pasos = a_estrella(tablero, inicio, bomba)
    if camino is None:
        print("\nNo hay ningun camino hasta la bomba.")
        return

    print(f"\nCamino encontrado en {pasos} pasos:")
    print(" -> ".join(map(str, camino)))
    imprimir(marcar(tablero, camino))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "t_pathfinding.json")
