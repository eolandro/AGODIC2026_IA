import json

ARCHIVO = "ramas_grafo.json"
ATAJOS = {"s": "si", "sí": "si", "n": "no"}


def cargar_grafo():
    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def pedir_opcion(pregunta, opciones):
    formato = "/".join(opciones)
    while True:
        respuesta = input(f"{pregunta} [{formato}]: ").strip().lower()
        respuesta = ATAJOS.get(respuesta, respuesta)
        if respuesta in opciones:
            return respuesta
        print(f"Respuesta no válida. Opciones: {formato}")


def listar_figuras(nodos):
    # Una figura es cualquier destino que ya no tiene más preguntas
    return [destino
            for nodo in nodos.values()
            for destino in nodo["opciones"].values()
            if destino not in nodos]


def jugar_ronda(grafo):
    nodos = grafo["nodos"]
    actual = grafo["inicio"]
    while actual in nodos:
        opciones = nodos[actual]["opciones"]
        respuesta = pedir_opcion(nodos[actual]["pregunta"], opciones)
        actual = opciones[respuesta]
    return actual


def main():
    try:
        grafo = cargar_grafo()
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"No se pudo leer {ARCHIVO}")
        return

    print("===== ADIVINA LA FIGURA =====")
    print("Piensa en una de estas figuras:")
    for figura in listar_figuras(grafo["nodos"]):
        print(f" - {figura}")

    while True:
        print()
        figura = jugar_ronda(grafo)
        print(f"\n¡La figura en la que piensas es: {figura}!")
        if pedir_opcion("\n¿Quieres jugar otra vez?", ["si", "no"]) == "no":
            break

    print("\n¡Gracias por jugar!")


if __name__ == "__main__":
    main()
