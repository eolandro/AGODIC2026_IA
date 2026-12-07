import json


def cargar_grafo(archivo="rel.json"):
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{archivo}'.")
        return {}
    except json.JSONDecodeError:
        print(f"Error: el archivo '{archivo}' no tiene un formato JSON válido.")
        return {}

    grafo = {}

    if isinstance(datos, list):
        for padre, hijo in datos:
            grafo.setdefault(padre, []).append(hijo)

    elif isinstance(datos, dict):
        def recorrer(nodo):
            nombre = nodo["name"]
            grafo.setdefault(nombre, [])
            for hijo in nodo.get("children", []):
                grafo[nombre].append(hijo["name"])
                recorrer(hijo)
        recorrer(datos)

    return grafo


def pa(inicio, objetivo, archivo="rel.json"):
    grafo = cargar_grafo(archivo)
    if not grafo:
        print("El árbol está vacío o no se pudo cargar.\n")
        return False

    cola = [(inicio, [inicio])]
    explorados = []

    while cola:
        nodo, ruta = cola.pop(0)
        explorados.append(nodo)

        if nodo == objetivo:
            print(f"PA: ¡Se encontró '{objetivo}'!")
            print(f"Ruta: {' -> '.join(ruta)}")
            print(f"Nodos explorados: {explorados}\n")
            return True

        for hijo in grafo.get(nodo, []):
            cola.append((hijo, ruta + [hijo]))

    print(f"PA: No se encontró '{objetivo}'.\n")
    return False


def _profundidad(grafo, nodo, objetivo, explorados, ruta):
    explorados.append(nodo)

    if nodo == objetivo:
        print(f"PP: ¡Se encontró '{objetivo}'!")
        print(f"Ruta: {' -> '.join(ruta)}")
        print(f"Nodos explorados: {explorados}\n")
        return True

    for hijo in reversed(grafo.get(nodo, [])):
        if _profundidad(grafo, hijo, objetivo, explorados, ruta + [hijo]):
            return True
    return False


def pp(inicio, objetivo, archivo="rel.json"):
    grafo = cargar_grafo(archivo)
    if not grafo:
        print("El árbol está vacío o no se pudo cargar.\n")
        return False

    if not _profundidad(grafo, inicio, objetivo, [], [inicio]):
        print(f"PP: No se encontró '{objetivo}'.\n")
        return False
    return True


def main():
    print("********************** BÚSQUEDAS **************************")
    print("Primero en Anchura       -> pa('O', 'OKEN')  o  pa('A', 'AC', 'grafo.json')")
    print("Primero en Profundidad   -> pp('O', 'OKEN')  o  pp('A', 'AC', 'grafo.json')")
    print("Si no escribes archivo se usa rel.json. Escribe 'q' para salir.\n")

    while True:
        comando = input("Escribe la búsqueda: ").strip()

        if comando.lower() in ("q", "bye"):
            print("Programa finalizado.")
            break

        try:
            eval(comando, {"__builtins__": {}}, {"pa": pa, "pp": pp})
        except Exception as e:
            print(f"Error al ejecutar la instrucción: {e}")
            print("Sintaxis correcta: pp('O', 'OKEN') o pa('O', 'OKEN')\n")


if __name__ == "__main__":
    main()
