import json
from pathlib import Path


archivo = Path(__file__).parent / "gra.json"
if archivo.exists():
    relaciones = json.loads(archivo.read_text(encoding="utf-8"))
else:
    print("Falta el archivo gra.json junto a este programa")
    relaciones = []

grafo = {}
for padre, hijo in relaciones:
    grafo.setdefault(padre, []).append(hijo)
    grafo.setdefault(hijo, [])


def profundidad(nodo, objetivo, visitados):
    visitados.append(nodo)
    print("Entro a", nodo)

    if nodo == objetivo:
        return [nodo]

    for hijo in grafo[nodo]:
        camino = profundidad(hijo, objetivo, visitados)
        if camino:
            return [nodo] + camino
        print("Regreso a", nodo)

    return []


def pedir(texto, salir=False):
    while True:
        dato = input(texto).strip()
        if salir and dato == "q":
            return "q"
        for nodo in grafo:
            if nodo.lower() == dato.lower():
                return nodo
        print("Ese nodo no existe. Opciones:", ", ".join(grafo))


print("********************** PRIMERO EN PROFUNDIDAD **********************")
if grafo:
    print("Nodos:", ", ".join(grafo))
    print("Ejemplo ---> Nodo de inicio: O      Nodo meta: OKEN")

while grafo:
    inicio = pedir("\nNodo de inicio (q para salir): ", True)
    if inicio == "q":
        print("Programa terminado.")
        break
    meta = pedir("Nodo meta: ")

    print("\n--- Primero en Profundidad:", inicio, "->", meta, "---")
    visitados = []
    camino = profundidad(inicio, meta, visitados)

    if camino:
        print("Ruta encontrada :", " -> ".join(camino))
    else:
        print("No hay ruta de", inicio, "a", meta)
    print("Orden explorado :", " , ".join(visitados))
