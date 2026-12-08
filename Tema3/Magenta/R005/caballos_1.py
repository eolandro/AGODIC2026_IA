anillo = [(0, 0), (1, 2), (2, 0), (0, 1), (2, 2), (1, 0), (0, 2), (2, 1)]

inicial = [["CN", ".", "CN"],
           [".", ".", "."],
           ["CB", ".", "CB"]]


def imprimir_tablero(tablero):
    for fila in tablero:
        print(" ".join(fila))
    print()


def girar(tablero, saltos):
    nuevo = [[".", ".", "."] for _ in range(3)]
    for i, (fila, col) in enumerate(anillo):
        if tablero[fila][col] != ".":
            nf, nc = anillo[(i + saltos) % len(anillo)]
            nuevo[nf][nc] = tablero[fila][col]
    return nuevo


def intercambiado(tablero):
    blancos_arriba = tablero[0][0] == "CB" and tablero[0][2] == "CB"
    negros_abajo = tablero[2][0] == "CN" and tablero[2][2] == "CN"
    return blancos_arriba and negros_abajo


def pedir_sentido():
    print("¿Hacia dónde giran los caballos?")
    print("1. Sentido horario")
    print("2. Sentido antihorario")
    opcion = input("Opción: ").strip()
    while opcion not in ("1", "2"):
        opcion = input("Opción inválida, escribe 1 o 2: ").strip()
    print()
    return 1 if opcion == "1" else -1


def main():
    print("PROBLEMA DE LOS CABALLOS")
    print("CN = caballo negro, CB = caballo blanco\n")

    tablero = inicial
    print("Estado inicial")
    imprimir_tablero(tablero)

    saltos = pedir_sentido()

    numero = 0
    while not intercambiado(tablero):
        tablero = girar(tablero, saltos)
        numero += 1
        if intercambiado(tablero):
            print(f"Estado final (estado {numero})")
        else:
            print(f"Estado {numero}")
        imprimir_tablero(tablero)

    print(f"¡Los caballos intercambiaron lugares en {numero} estados!")


if __name__ == "__main__":
    main()
