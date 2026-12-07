import json
import os
import random


def leer_grafo(archivo="sc.json"):
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), archivo)
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{archivo}'.")
        return []
    except json.JSONDecodeError:
        print(f"Error: el archivo '{archivo}' no tiene un formato JSON válido.")
        return []


def vecinos_de(grafo, nodo):
    vecinos = []
    for origen, destino, peso in grafo:
        if origen == nodo:
            vecinos.append((destino, peso))
        elif destino == nodo:
            vecinos.append((origen, peso))
    return vecinos


def escalar(inicio, objetivo, limite, archivo, menor):
    grafo = leer_grafo(archivo)
    if not grafo:
        print("El grafo está vacío o no se pudo cargar.\n")
        return False

    actual = inicio
    camino = [actual]
    memoria = []
    pasos = 0

    print(f"\n--- Inicio del recorrido ---")
    print(f"Paso 0 | Nodo actual: '{actual}' | Memoria: {memoria}")

    while pasos < limite:
        if actual == objetivo:
            print(f"\n¡Éxito! Se encontró '{objetivo}' en {pasos} pasos.")
            print(f"Ruta: {' -> '.join(camino)}")
            print(f"Memoria final: {memoria}\n")
            return True

        candidatos = [v for v in vecinos_de(grafo, actual) if v[0] not in memoria]

        if not candidatos:
            print(f"\nCamino bloqueado en '{actual}': no hay vecinos fuera de la memoria {memoria}.")
            break

        if menor:
            mejor_peso = min(peso for _, peso in candidatos)
        else:
            mejor_peso = max(peso for _, peso in candidatos)

        empates = [c for c in candidatos if c[1] == mejor_peso]

        if len(empates) > 1:
            elegido = random.choice(empates)
            print(f"  [AZAR] Empate en '{actual}' con peso {mejor_peso} entre {[e[0] for e in empates]}. Se eligió '{elegido[0]}'.")
        else:
            elegido = empates[0]

        memoria.append(actual)
        if len(memoria) > 3:
            memoria.pop(0)

        actual, peso = elegido
        camino.append(actual)
        pasos += 1

        print(f"Paso {pasos} | Salto a: '{actual}' (peso {peso}) | Memoria: {memoria}")

    print(f"\nNo se alcanzó '{objetivo}' dentro del límite de {limite} pasos.")
    print(f"Ruta recorrida: {' -> '.join(camino)}\n")
    return False


def EC(inicio, objetivo, limite=50, archivo="sc.json"):
    print("\n================ Estrategia Corta (EC) ================")
    return escalar(inicio, objetivo, limite, archivo, True)


def EL(inicio, objetivo, limite=50, archivo="sc.json"):
    print("\n================ Estrategia Larga (EL) ================")
    return escalar(inicio, objetivo, limite, archivo, False)


def hill(inicio, objetivo, archivo="sc.json", pasos=50):
    return EC(inicio, objetivo, pasos, archivo)


def main():
    print("********************** SUBIR LA COLINA **********************")
    print("Estrategia corta  -> EC('Ñ', 'A', 50)")
    print("Estrategia larga  -> EL('P', 'U', 50)")
    print("Con archivo       -> hill('Ñ', 'A', 'sc.json', 50)")
    print("Escribe 'q' para salir.\n")

    while True:
        comando = input("Ingrese la búsqueda: ").strip()

        if comando.lower() in ("q", "bye"):
            print("Programa finalizado.")
            break

        try:
            eval(comando, {"__builtins__": {}}, {"EC": EC, "EL": EL, "hill": hill})
        except Exception as e:
            print(f"Error al ejecutar la instrucción: {e}\n")


if __name__ == "__main__":
    main()
