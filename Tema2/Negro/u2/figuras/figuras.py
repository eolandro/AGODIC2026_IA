import json


class GrafoFiguras:
    def __init__(self, ruta_json):
        # Carga el arbol de decision desde el archivo JSON externo
        with open(ruta_json, encoding="utf-8") as f:
            datos = json.load(f)
        self.inicio = datos["inicio"]
        self.nodos = datos["nodos"]

    def figuras_disponibles(self):
        # Recorre todos los nodos resultado y extrae las figuras
        figuras = []
        for nodo in self.nodos.values():
            if nodo["tipo"] == "resultado":
                figuras.append(nodo["figura"])
        return figuras

    def identificar(self):
        nodo_actual = self.inicio
        historial = []

        while True:
            nodo = self.nodos[nodo_actual]

            if nodo["tipo"] == "resultado":
                print("\nLa figura es:", nodo["figura"])
                break

            texto = nodo["texto"]
            transiciones = nodo["transiciones"]
            historial.append(f"Nodo {nodo_actual}: {texto}")

            # Muestra las opciones validas de este nodo
            opciones = "/".join(transiciones.keys())
            respuesta = input(f"{texto} ({opciones})\n> ").strip().lower()

            if respuesta not in transiciones:
                print("Respuesta no valida. Intenta de nuevo.\n")
                continue

            nodo_actual = transiciones[respuesta]

        return historial


if __name__ == "__main__":
    grafo = GrafoFiguras("arbol.json")

    print("=== Identificador de Figuras Geometricas ===")
    print("Piensa en una figura de esta lista:")
    for figura in grafo.figuras_disponibles():
        print(f"  - {figura}")
    print()

    grafo.identificar()
