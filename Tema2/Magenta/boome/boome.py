import random

ARCHIVO = "tablero.txt"
COLUMNAS = 10
SEMILLA = 42              # Quítala si quieres una partida distinta cada vez
DESACTIVADORES = 6

P_POSITIVO_BOMBA = 0.9    # El sensor marca 1 cuando sí hay bomba
P_POSITIVO_VACIO = 0.2    # El sensor marca 1 aunque no haya bomba
MAX_LECTURAS = 3
UMBRAL = 0.08             # Equivale a tener 2 lecturas positivas de 3


def cargar_tablero(nombre):
    with open(nombre, "r", encoding="utf-8") as archivo:
        casillas = [int(dato) for dato in archivo.read().split()]
    if not casillas or any(c not in (0, 1) for c in casillas):
        raise ValueError("El tablero solo puede tener 0 y 1")
    return casillas


def leer_sensor(hay_bomba):
    probabilidad = P_POSITIVO_BOMBA if hay_bomba else P_POSITIVO_VACIO
    return int(random.random() < probabilidad)


def actualizar_bayes(previa, lectura):
    # La probabilidad sube con un positivo y baja con un negativo
    if lectura:
        con_bomba, sin_bomba = P_POSITIVO_BOMBA, P_POSITIVO_VACIO
    else:
        con_bomba, sin_bomba = 1 - P_POSITIVO_BOMBA, 1 - P_POSITIVO_VACIO
    evidencia = con_bomba * previa + sin_bomba * (1 - previa)
    return con_bomba * previa / evidencia


def revisar_casilla(hay_bomba, previa):
    lecturas = []
    probabilidad = previa

    for numero in range(1, MAX_LECTURAS + 1):
        lectura = leer_sensor(hay_bomba)
        lecturas.append(lectura)
        probabilidad = actualizar_bayes(probabilidad, lectura)
        print(f"   L{numero} = {lectura}  ->  P(bomba) = {probabilidad:.4f}")

        # Con dos negativos ya no hace falta la tercera lectura
        if lecturas == [0, 0]:
            break

    return probabilidad >= UMBRAL, lecturas


def imprimir_tablero(casillas, desactivadas, explosion):
    print("\n======= TABLERO =======")
    for i, casilla in enumerate(casillas):
        if i == explosion:
            simbolo = "X"      # Aquí explotó
        elif i in desactivadas:
            simbolo = "D"      # Bomba desactivada
        else:
            simbolo = str(casilla)
        print(simbolo, end="\n" if (i + 1) % COLUMNAS == 0 else " ")
    print("\nD = desactivada   X = explosión   1 = bomba sin pisar")


def main():
    try:
        casillas = cargar_tablero(ARCHIVO)
    except (FileNotFoundError, ValueError) as error:
        print(f"No se pudo cargar el tablero: {error}")
        return

    random.seed(SEMILLA)
    total_bombas = sum(casillas)
    previa = total_bombas / len(casillas)
    equipo = DESACTIVADORES
    desactivadas = set()
    explosion = None

    print("********** INICIANDO SIMULACIÓN BOOM_BAY **********")

    for i, hay_bomba in enumerate(casillas):
        print(f"\nCasilla {i}:")
        alerta, lecturas = revisar_casilla(hay_bomba, previa)

        if not alerta:
            print(f"   Sin alerta {lecturas}")
        elif equipo == 0:
            print(f"   ALERTA {lecturas}, pero ya no hay desactivadores")
        else:
            equipo -= 1
            if hay_bomba:
                desactivadas.add(i)
                print(f"   ALERTA {lecturas}: ¡bomba DESACTIVADA!")
            else:
                print(f"   ALERTA {lecturas}: falso positivo")
            print(f"   Desactivadores: {equipo} | "
                  f"Bombas faltantes: {total_bombas - len(desactivadas)}/{total_bombas}")

        if hay_bomba and i not in desactivadas:
            explosion = i
            print(f"\n¡BOOM! Boomy pisó una bomba en la casilla {i}.")
            break

    print("\n=== FIN DE LA SIMULACIÓN ===")
    if explosion is None:
        print("¡Boomy completó todo el mapa!")
    else:
        print("Boomy no logró llegar al final.")
    print(f"Bombas sin desactivar: {total_bombas - len(desactivadas)}")
    print(f"Desactivadores sobrantes: {equipo}")
    imprimir_tablero(casillas, desactivadas, explosion)


if __name__ == "__main__":
    main()
