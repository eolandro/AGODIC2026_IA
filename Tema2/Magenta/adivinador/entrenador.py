import json

ENTRADA = "animales.json"
SALIDA = "tabla_pesos.json"


def preguntar(animal, caracteristica):
    while True:
        respuesta = input(f"¿{animal} cumple con '{caracteristica}'? (1=Sí, 0=No): ").strip()
        if respuesta in ("0", "1"):
            return int(respuesta)
        print("Solo se acepta 1 o 0.")


def calcular_pesos(cantidad):
    return [1 << posicion for posicion in range(cantidad - 1, -1, -1)]


def calcular_total(respuestas, pesos):
    return sum(r * p for r, p in zip(respuestas, pesos))


def buscar_empate(tabla):
    grupos = {}
    for animal, respuestas in tabla.items():
        grupos.setdefault(tuple(respuestas), []).append(animal)
    for grupo in grupos.values():
        if len(grupo) > 1:
            return grupo
    return None


def pedir_caracteristica(existentes):
    usadas = [c.lower() for c in existentes]
    while True:
        nueva = input("Escribe una característica NUEVA: ").strip().title()
        if not nueva:
            print("No puede quedar vacía.")
        elif nueva.lower() in usadas:
            print("Esa característica ya existe.")
        else:
            return nueva


def mostrar_matriz(caracteristicas, pesos, tabla):
    ancho = max(len(c) for c in caracteristicas)
    print("\n========== MATRIZ FINAL ==========")
    for animal, respuestas in tabla.items():
        print(f"\n{animal}  (total: {calcular_total(respuestas, pesos)})")
        for nombre, peso, valor in zip(caracteristicas, pesos, respuestas):
            print(f"   {nombre:<{ancho}}  peso {peso:>6}  ->  {valor}")


def main():
    try:
        with open(ENTRADA, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"No se pudo leer {ENTRADA}. Ejecuta primero Inicializador.py")
        return

    caracteristicas = datos["caracteristicas"]
    tabla = {}
    for animal in datos["animales"]:
        print(f"\n--- {animal} ---")
        tabla[animal] = [preguntar(animal, c) for c in caracteristicas]

    empate = buscar_empate(tabla)
    while empate:
        print("\nEstos animales tienen las mismas respuestas:", ", ".join(empate))
        nueva = pedir_caracteristica(caracteristicas)
        caracteristicas.insert(0, nueva)
        for animal in tabla:
            tabla[animal].insert(0, preguntar(animal, nueva))
        empate = buscar_empate(tabla)

    pesos = calcular_pesos(len(caracteristicas))
    mostrar_matriz(caracteristicas, pesos, tabla)

    registros = [
        {"nombre": animal, "respuestas": resp, "total": calcular_total(resp, pesos)}
        for animal, resp in tabla.items()
    ]
    with open(SALIDA, "w", encoding="utf-8") as archivo:
        json.dump({"caracteristicas": caracteristicas, "pesos": pesos, "tabla": registros},
                  archivo, indent=4, ensure_ascii=False)

    print(f"\nEntrenamiento guardado en {SALIDA}")


if __name__ == "__main__":
    main()
