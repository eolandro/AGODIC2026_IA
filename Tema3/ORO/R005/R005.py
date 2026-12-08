CAMINO = [(0, 0), (1, 2), (2, 0), (0, 1), (2, 2), (1, 0), (0, 2), (2, 1)]  # anillo horario
INICIO = {'CB1': 0, 'CB2': 6, 'CN1': 2, 'CN2': 4}                           # índice en el anillo
OBJETIVO = {'CB1': (2, 2), 'CB2': (2, 0), 'CN1': (0, 2), 'CN2': (0, 0)}
PIEZAS = list(INICIO)

def posiciones(n, sentido):
    """Posición de cada caballo tras n pasos (turnos rotativos CB1, CB2, CN1, CN2)."""
    return {p: CAMINO[(i + sentido * ((n - j + 3) // 4)) % 8]
            for j, (p, i) in enumerate(INICIO.items())}

def imprimir(pos):
    tablero = [['.'] * 3 for _ in range(3)]
    for pieza, (f, c) in pos.items():
        tablero[f][c] = pieza
    sep = "+-----+-----+-----+"
    filas = ["|" + "".join(f" {x:3s} |" for x in fila) + "\n" + sep for fila in tablero]
    print(sep, *filas, sep="\n", end="\n\n")

def ejecutar_juego():
    print("------------ R005 Intercambio Caballos --------------\n")
    opcion = input("Sentido de rotación (1 = horario, 2 = antihorario): ").strip()
    while opcion not in ('1', '2'):
        opcion = input("Opción inválida. Ingresa 1 o 2: ").strip()

    sentido = 1 if opcion == '1' else -1
    nombre = "HORARIO" if sentido == 1 else "ANTIHORARIO"
    estados = [posiciones(n, sentido) for n in range(17)]

    print("--- ESTADO INICIAL ---")
    imprimir(estados[0])
    for n in range(1, 17):
        pieza = PIEZAS[(n - 1) % 4]
        print(f"Paso {n}: Se mueve {pieza} de {estados[n-1][pieza]} a {estados[n][pieza]} ({nombre})")
        imprimir(estados[n])

    print("¡Los caballos intercambiaron posiciones!" if estados[-1] == OBJETIVO
          else "El estado final no coincide con el objetivo.")

if __name__ == "__main__":
    ejecutar_juego()
