from collections import deque

OPCIONES_COLOR = ["rojo", "azul", "verde", "amarillo", "naranja", "morado"]


def medir_region_conectada(cuadricula):
    filas, columnas = len(cuadricula), len(cuadricula[0])
    color_origen = cuadricula[0][0]
    conquistadas = {(0, 0)}
    cola = deque([(0, 0)])
    perimetro = set()

    while cola:
        f, c = cola.popleft()
        for df, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nf, nc = f + df, c + dc
            if 0 <= nf < filas and 0 <= nc < columnas and (nf, nc) not in conquistadas:
                if cuadricula[nf][nc] == color_origen:
                    conquistadas.add((nf, nc))
                    cola.append((nf, nc))
                else:
                    perimetro.add((nf, nc))

    return len(conquistadas), len(perimetro), conquistadas


def proyectar_jugada(cuadricula, nuevo_color):
    tablero_simulado = [fila[:] for fila in cuadricula]
    if tablero_simulado[0][0] == nuevo_color:
        return tablero_simulado

    _, _, region = medir_region_conectada(tablero_simulado)
    for f, c in region:
        tablero_simulado[f][c] = nuevo_color
    return tablero_simulado


def seleccionar_jugada_optima(cuadricula, horizonte=5, ramas=10):
    meta_celdas = len(cuadricula) * len(cuadricula[0])
    exploracion = [(0.0, [], cuadricula)]

    for _ in range(horizonte):
        siguientes = []
        for _, historial, estado in exploracion:
            actuales, _, _ = medir_region_conectada(estado)
            if actuales == meta_celdas:
                siguientes.append((10000.0, historial, estado))
                continue

            for color in OPCIONES_COLOR:
                if color == estado[0][0]:
                    continue
                futuro = proyectar_jugada(estado, color)
                ganadas, borde, _ = medir_region_conectada(futuro)
                valor = ganadas + (0.35 * borde)
                if ganadas == meta_celdas:
                    valor += 1500.0
                siguientes.append((valor, historial + [color], futuro))

        siguientes.sort(key=lambda x: x[0], reverse=True)
        exploracion = siguientes[:ramas]

    return exploracion[0][1][0] if exploracion and exploracion[0][1] else OPCIONES_COLOR[0]