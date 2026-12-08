
"""R006: recorrer las 64 casillas de un tablero 8x8 sin repetir."""

SALTOS = ((2, 1), (1, 2), (-1, 2), (-2, 1),
          (-2, -1), (-1, -2), (1, -2), (2, -1))


def disponibles(tablero, fila, columna):
    opciones = []
    for df, dc in SALTOS:
        f, c = fila + df, columna + dc
        if 0 <= f < 8 and 0 <= c < 8 and tablero[f][c] == 0:
            opciones.append((f, c))
    return opciones


def recorrer(tablero, fila, columna, paso):
    tablero[fila][columna] = paso
    if paso == 64:
        return True

    # Primero se intenta la casilla que tiene menos salidas libres.
    opciones = []
    for f, c in disponibles(tablero, fila, columna):
        salidas = len(disponibles(tablero, f, c))
        opciones.append((salidas, f, c))
    opciones.sort()

    for salidas, f, c in opciones:
        if recorrer(tablero, f, c, paso + 1):
            return True

    # Si no se puede continuar, se regresa para probar otra opcion.
    tablero[fila][columna] = 0
    return False


def main():
    print("RECORRIDO DEL CABALLO EN TABLERO 8x8")

    # Solicitar la casilla inicial
    fila = int(input("Ingresa la fila inicial (1-8): ")) - 1
    columna = int(input("Ingresa la columna inicial (1-8): ")) - 1

    if not (0 <= fila < 8 and 0 <= columna < 8):
        print("Casilla no valida. Debes ingresar valores del 1 al 8.")
        return

    tablero = [[0] * 8 for _ in range(8)]

    if recorrer(tablero, fila, columna, 1):
        for fila_tablero in tablero:
            print(" ".join(f"{paso:2}" for paso in fila_tablero))
        print("Los numeros indican el orden de las 64 visitas.")
        print("El recorrido comienza en la casilla seleccionada.")
    else:
        print("No se encontro un recorrido.")


if __name__ == "__main__":
    main()
