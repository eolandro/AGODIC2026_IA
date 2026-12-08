import json
from pathlib import Path


archivo = Path(__file__).parent / "colina.json"
if archivo.exists():
    conexiones = json.loads(archivo.read_text(encoding="utf-8"))
else:
    print("Falta el archivo colina.json junto a este programa")
    conexiones = []

grafo = {}
for a, b, peso in conexiones:
    grafo.setdefault(a, {})[b] = peso
    grafo.setdefault(b, {})[a] = peso


def subir(inicio, meta, corto):
    actual = inicio
    camino = [inicio]
    anteriores = []
    total = 0

    for paso in range(1, 13):
        if actual == meta:
            return camino, total, True

        # los últimos 3 nodos no se pueden volver a visitar
        opciones = {}
        for vecino in grafo[actual]:
            if vecino not in anteriores:
                opciones[vecino] = grafo[actual][vecino]

        if not opciones:
            print("Sin salida en", actual)
            return camino, total, False

        orden = sorted(opciones, key=lambda v: (opciones[v], v))
        if corto:
            siguiente = orden[0]
        else:
            mayor = opciones[orden[-1]]
            siguiente = [v for v in orden if opciones[v] == mayor][0]

        print("Paso", paso, ": en", actual, "opciones", opciones, "->", siguiente)

        anteriores.append(actual)
        if len(anteriores) > 3:
            anteriores.pop(0)
        total += opciones[siguiente]
        actual = siguiente
        camino.append(actual)

    if actual != meta:
        print("Se llegó al límite de 12 pasos sin encontrar la meta")
    return camino, total, actual == meta


def pedir(texto, salir=False):
    while True:
        dato = input(texto).strip()
        if salir and dato == "q":
            return "q"
        for nodo in grafo:
            if nodo.lower() == dato.lower():
                return nodo
        print("Ese nodo no existe. Opciones:", ", ".join(sorted(grafo)))


print("********************** SUBIR LA COLINA **********************")
if grafo:
    print("Nodos:", ", ".join(sorted(grafo)))
    print("Ejemplo ---> Nodo de inicio: Ñ      Nodo meta: A")
    print("Se prueban las dos estrategias: la corta (menor peso) y la larga (mayor peso).")

while grafo:
    inicio = pedir("\nNodo de inicio (q para salir): ", True)
    if inicio == "q":
        print("Programa terminado.")
        break
    meta = pedir("Nodo meta: ")

    for nombre, corto in (("CORTA", True), ("LARGA", False)):
        print("\n--- Estrategia", nombre + ":", inicio, "->", meta, "---")
        camino, total, llego = subir(inicio, meta, corto)
        if llego:
            print(">> LLEGÓ | ruta:", " -> ".join(camino), "| costo:", total)
        else:
            print(">> NO LLEGÓ | ruta:", " -> ".join(camino), "| costo:", total)
