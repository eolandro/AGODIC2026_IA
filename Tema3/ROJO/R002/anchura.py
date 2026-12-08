import json
import os

ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "arbol.json")
with open(ruta, encoding="utf-8") as f:
    pares = json.load(f)

# Diccionario: cada nodo con la lista de sus hijos
arbol = {}
for padre, hijo in pares:
    arbol.setdefault(padre, []).append(hijo)
    arbol.setdefault(hijo, [])


def anchura(inicio, meta):
    cola = [[inicio]]                 
    visitados = []
    while cola:
        print(f"  Cola: {[c[-1] for c in cola]}")
        camino = cola.pop(0)          
        nodo = camino[-1]
        visitados.append(nodo)
        print(f"  Visito: {nodo} (nivel {len(camino) - 1})")
        if nodo == meta:
            print(f"\nMeta '{meta}' encontrada")
            print(f"Camino: {' -> '.join(camino)}")
            print(f"Visitados: {visitados}\n")
            return
        for hijo in arbol[nodo]:      
            cola.append(camino + [hijo])
    print(f"\n'{meta}' no se encontró desde '{inicio}'\n")


def mostrar_arbol(nodo, nivel=0):
    print("    " * nivel + ("└── " if nivel else "") + nodo)
    for hijo in arbol[nodo]:
        mostrar_arbol(hijo, nivel + 1)


raiz = pares[0][0]                    
print("=" * 55)
print("           BÚSQUEDA PRIMERO EN ANCHURA (BFS)           ")
print("=" * 55)
print("\nÁrbol cargado desde arbol.json:\n")
mostrar_arbol(raiz)
print("\nNodos:", ", ".join(arbol))
print("Ejemplo: anchura('O', 'OJCM')   |   'salir' para terminar\n")

while True:
    comando = input(">> ").strip()
    if comando.lower() == "salir":
        break
    try:
        nombre, datos = comando.split("(", 1)
        inicio, meta = [d.strip(" '\")").upper() for d in datos.split(",")]
        if nombre.strip() != "anchura" or inicio not in arbol or meta not in arbol:
            raise ValueError
        anchura(inicio, meta)
    except ValueError:
        print("Comando o nodo no válido. Ejemplo: anchura('O', 'OJCM')\n")
