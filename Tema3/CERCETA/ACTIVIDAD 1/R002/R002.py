import json
from collections import deque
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


def anchura(inicio, objetivo):
    cola = deque([inicio])
    padres = {inicio: inicio}
    visitados = []

    while cola:
        nodo = cola.popleft()
        visitados.append(nodo)

        if nodo == objetivo:
            camino = [nodo]
            while camino[-1] != inicio:
                camino.append(padres[camino[-1]])
            camino.reverse()
            return camino, visitados

        for hijo in grafo[nodo]:
            if hijo not in padres:
                padres[hijo] = nodo
                cola.append(hijo)

    return [], visitados


def pedir(texto, salir=False):
    while True:
        dato = input(texto).strip()
        if salir and dato == "q":
            return "q"
        for nodo in grafo:
            if nodo.lower() == dato.lower():
                return nodo
        print("Ese nodo no existe. Opciones:", ", ".join(grafo))


print("********************** PRIMERO EN ANCHURA **********************")
if grafo:
    print("Nodos:", ", ".join(grafo))
    print("Ejemplo ---> Nodo de inicio: O      Nodo meta: OKEN")

while grafo:
    inicio = pedir("\nNodo de inicio (q para salir): ", True)
    if inicio == "q":
        print("Programa terminado.")
        break
    meta = pedir("Nodo meta: ")

    print("\n--- Primero en Anchura:", inicio, "->", meta, "---")
    camino, visitados = anchura(inicio, meta)

    if camino:
        print("Ruta encontrada :", " -> ".join(camino))
        print("Aristas         :", len(camino) - 1)
    else:
        print("No hay ruta de", inicio, "a", meta)
    print("Orden explorado :", " , ".join(visitados))
