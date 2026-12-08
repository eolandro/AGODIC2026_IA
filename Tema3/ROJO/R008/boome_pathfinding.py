import argparse
import heapq
import json

MOVIMIENTOS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # arriba, abajo, izq, der


def leer_tablero(ruta):
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)


def crear_mapa(tablero):
    mapa = []
    inicio = meta = None
    for i, fila in enumerate(tablero):
        nueva = []
        for j, celda in enumerate(fila):
            celda = str(celda).upper()
            if celda == "R":
                inicio = (i, j)
            elif celda == "B":
                meta = (i, j)
            elif celda == "0":
                celda = "."
            nueva.append(celda)
        mapa.append(nueva)
    return mapa, inicio, meta


def heuristica(casilla, meta):
    return abs(casilla[0] - meta[0]) + abs(casilla[1] - meta[1])


def vecinos(mapa, casilla):
    filas, columnas = len(mapa), len(mapa[0])
    for df, dc in MOVIMIENTOS:
        f, c = casilla[0] + df, casilla[1] + dc
        if 0 <= f < filas and 0 <= c < columnas and mapa[f][c] != "X":
            yield (f, c)


def a_estrella(mapa, inicio, meta):
    contador = 0
    abierta = [(heuristica(inicio, meta), heuristica(inicio, meta), contador, inicio)]
    g = {inicio: 0}
    padre = {inicio: None}
    cerrada = set()
    paso = 1

    while abierta:
        f_actual, h_actual, _, actual = heapq.heappop(abierta)
        if actual in cerrada:
            continue
        cerrada.add(actual)

        print(f"\nPaso {paso}: se expande {actual} -> g={g[actual]}, h={h_actual}, f={f_actual}")

        if actual == meta:
            print("   ¡Se llegó a la bomba!")
            camino = []
            while actual is not None:
                camino.append(actual)
                actual = padre[actual]
            return camino[::-1], len(cerrada)

        for vecino in vecinos(mapa, actual):
            if vecino in cerrada:
                continue
            nuevo_g = g[actual] + 1
            if nuevo_g < g.get(vecino, float("inf")):
                g[vecino] = nuevo_g
                padre[vecino] = actual
                h = heuristica(vecino, meta)
                contador += 1
                heapq.heappush(abierta, (nuevo_g + h, h, contador, vecino))
                print(f"   Vecino {vecino}: g={nuevo_g}, h={h}, f={nuevo_g + h}")

        pendientes = sorted({(f, c) for f, _, _, c in abierta if c not in cerrada})
        print(f"   Lista abierta: {[(c, f) for f, c in pendientes]}")
        paso += 1

    return None, len(cerrada)


def imprimir_tablero(mapa, titulo, camino=None):
    print(f"\n================ {titulo} ================")
    print("    " + " ".join(str(c) for c in range(len(mapa[0]))))
    for i, fila in enumerate(mapa):
        celdas = []
        for j, celda in enumerate(fila):
            if camino and (i, j) in camino and celda == ".":
                celdas.append("*")
            else:
                celdas.append(celda)
        print(f" {i}  " + " ".join(celdas))
    print("=" * (34 + len(titulo)))


def imprimir_heuristica(mapa, meta):
    print("\n======== HEURÍSTICA h(n): saltos para llegar a B ========")
    print("     " + "".join(f"{c:>3}" for c in range(len(mapa[0]))))
    for i, fila in enumerate(mapa):
        celdas = []
        for j, celda in enumerate(fila):
            if celda in ("X", "B", "R"):
                celdas.append(f"{celda:>3}")
            else:
                celdas.append(f"{heuristica((i, j), meta):>3}")
        print(f" {i:>2}  " + "".join(celdas))


def validar(tablero):
    if not tablero or any(len(fila) != len(tablero[0]) for fila in tablero):
        return "Todas las filas del tablero deben tener el mismo número de casillas."
    celdas = [str(c).upper() for fila in tablero for c in fila]
    for c in celdas:
        if c not in ("0", "X", "R", "B"):
            return f"Símbolo no válido en el tablero: '{c}'. Usa 0, X, R o B."
    if celdas.count("R") != 1 or celdas.count("B") != 1:
        return "El tablero debe tener exactamente un robot (R) y una bomba (B)."
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("Tablero", nargs="?", default="tablero.json")
    args = parser.parse_args()

    tablero = leer_tablero(args.Tablero)
    error = validar(tablero)
    if error:
        print(error)
        return

    mapa, inicio, meta = crear_mapa(tablero)
    obstaculos = sum(fila.count("X") for fila in mapa)

    print("**************************************************")
    print("              INICIANDO BOOM  -  A*               ")
    print("**************************************************")
    print(f"Robot (R) en {inicio} | Bomba (B) en {meta} | Obstáculos (X): {obstaculos}")
    imprimir_tablero(mapa, "TABLERO INICIAL")
    imprimir_heuristica(mapa, meta)

    print("\n================ BÚSQUEDA A* ================")
    camino, expandidas = a_estrella(mapa, inicio, meta)

    print("\n=== FIN DE LA BÚSQUEDA ===")
    if camino is None:
        print("El robot no puede llegar a la bomba: está bloqueada por obstáculos.")
        return

    print(f"Camino encontrado ({len(camino) - 1} movimientos):")
    print("  " + " -> ".join(str(c) for c in camino))
    print(f"Casillas expandidas: {expandidas}")
    imprimir_tablero(mapa, "CAMINO DEL ROBOT (*)", set(camino))
    print("Bomba desactivada.")


if __name__ == "__main__":
    main()
