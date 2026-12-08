import json
import os

ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grafoclase.json")
with open(ruta, encoding="utf-8") as f:
    aristas = json.load(f)

# Diccionario: cada nodo con sus vecinos y el peso de la arista
grafo = {}
for a, b, peso in aristas:
    grafo.setdefault(a, {})[b] = peso
    grafo.setdefault(b, {})[a] = peso


def subir_colina(inicio, meta, limite, modo):
    actual = inicio
    camino = [actual]
    memoria = []
    costo = 0
    for salto in range(1, limite + 1):
        if actual == meta:
            break
        opciones = {v: p for v, p in grafo[actual].items() if v not in memoria}
        if not opciones:
            print(f"  Todos los vecinos de {actual} están en memoria: se atora")
            break
        if modo == "corto":
            siguiente = min(opciones, key=opciones.get)
        else:
            siguiente = max(opciones, key=opciones.get)
        memoria = (memoria + [actual])[-3:]      # solo los últimos 3
        costo += opciones[siguiente]
        print(f"  Salto {salto}: {actual} -> {siguiente} (peso {opciones[siguiente]}) | memoria {memoria}")
        actual = siguiente
        camino.append(actual)

    print(f"\nCamino {modo}: {' -> '.join(camino)}  | costo {costo}")
    print("Llegó a la meta\n" if actual == meta else "No llegó a la meta\n")


def corto(inicio, meta, limite):
    subir_colina(inicio, meta, limite, "corto")


def largo(inicio, meta, limite):
    subir_colina(inicio, meta, limite, "largo")


print("=" * 55)
print("         BÚSQUEDA SUBIR LA COLINA (HILL CLIMBING)")
print("=" * 55)
print("\nGrafo cargado desde grafoclase.json:\n")
for nodo, vecinos in grafo.items():
    conexiones = ", ".join(f"{v} ({p})" for v, p in vecinos.items())
    print(f"    {nodo:<3} ──> {conexiones}")
print("\nNodos:", ", ".join(grafo))
print("Ejemplos: corto('O', 'Q', 20)   largo('T', 'Ñ', 20)   |   'salir' para terminar\n")

while True:
    comando = input(">> ").strip()
    if comando.lower() == "salir":
        break
    try:
        nombre, datos = comando.split("(", 1)
        inicio, meta, limite = [d.strip(" '\")") for d in datos.split(",")]
        inicio, meta, limite = inicio.upper(), meta.upper(), int(limite)
        if inicio not in grafo or meta not in grafo:
            raise ValueError
        if nombre.strip() == "corto":
            corto(inicio, meta, limite)
        elif nombre.strip() == "largo":
            largo(inicio, meta, limite)
        else:
            raise ValueError
    except ValueError:
        print("Comando no válido. Ejemplos: corto('O', 'Q', 20)  largo('T', 'Ñ', 20)\n")
