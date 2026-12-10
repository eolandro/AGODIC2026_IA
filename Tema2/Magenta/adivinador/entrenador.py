"""
entrenador.py
Paso 2 de "Adivina quién": a cada característica le asigna un peso
binario (potencia de 2), captura si cada animal la tiene (1) o no (0)
y suma los pesos. Si dos animales quedan con la misma suma, pide una
característica nueva para desempatarlos. El resultado se guarda en
tabla_pesos.json
"""
import json

ARCHIVO_ENTRADA = "animales.json"
ARCHIVO_SALIDA = "tabla_pesos.json"


def cargar_datos():
    try:
        with open(ARCHIVO_ENTRADA, encoding="utf-8") as f:
            datos = json.load(f)
    except FileNotFoundError:
        print(f"No existe '{ARCHIVO_ENTRADA}'. Ejecuta primero inicializador.py")
        return None, None
    return datos["animales"], datos["caracteristicas"]


def calcular_pesos(n):
    # La primera característica es el bit más significativo: 2^(n-1) ... 2^0
    return [1 << (n - 1 - i) for i in range(n)]


def preguntar_si_no(mensaje):
    while True:
        r = input(f"{mensaje} [1=Sí / 0=No]: ").strip()
        if r in ("0", "1"):
            return int(r)
        print("  -> Solo se acepta 1 o 0.")


def capturar_matriz(animales, caracteristicas):
    matriz = {}
    for animal in animales:
        print(f"\n--- {animal.upper()} ---")
        matriz[animal] = [
            preguntar_si_no(f"  ¿{animal} tiene/es '{c}'?") for c in caracteristicas
        ]
    return matriz


def sumar_pesos(matriz, pesos):
    return {
        animal: sum(bit * peso for bit, peso in zip(fila, pesos))
        for animal, fila in matriz.items()
    }


def buscar_empate(totales):
    grupos = {}
    for animal, total in totales.items():
        grupos.setdefault(total, []).append(animal)
    for total, grupo in grupos.items():
        if len(grupo) > 1:
            return total, grupo
    return None, []


def pedir_nueva_caracteristica(caracteristicas):
    while True:
        nueva = input("  Nueva característica (palabra clave): ").strip()
        if not nueva:
            print("  -> No puede quedar vacía.")
        elif nueva.lower() in [c.lower() for c in caracteristicas]:
            print("  -> Esa característica ya existe.")
        else:
            return nueva


def resolver_empates(animales, caracteristicas, matriz):
    pesos = calcular_pesos(len(caracteristicas))
    totales = sumar_pesos(matriz, pesos)

    while True:
        print("\nSumas actuales:")
        for animal in animales:
            print(f"  {animal:<14}{totales[animal]:>8}")

        valor, empatados = buscar_empate(totales)
        if not empatados:
            print("\nSin empates: cada animal tiene una suma única.")
            return pesos, totales

        print(f"\n[!] Empate en {valor}: {', '.join(empatados)}")
        print("    Agrega una característica que los diferencie.")
        nueva = pedir_nueva_caracteristica(caracteristicas)

        # La nueva se agrega al inicio para que tenga el peso más alto
        caracteristicas.insert(0, nueva)
        for animal in animales:
            matriz[animal].insert(0, preguntar_si_no(f"  ¿{animal} tiene/es '{nueva}'?"))

        pesos = calcular_pesos(len(caracteristicas))
        totales = sumar_pesos(matriz, pesos)


def imprimir_tabla(animales, caracteristicas, pesos, matriz, totales):
    columnas = [f"C{i + 1}" for i in range(len(caracteristicas))]
    ancho = 4

    print("\n" + "#" * 70)
    print("  TABLA FINAL DE ENTRENAMIENTO")
    print("#" * 70)
    print(f"{'Animal':<14}" + "".join(f"{c:>{ancho}}" for c in columnas) + f"{'Suma':>9}")
    print("." * (14 + ancho * len(columnas) + 9))
    for animal in animales:
        fila = "".join(f"{bit:>{ancho}}" for bit in matriz[animal])
        print(f"{animal:<14}{fila}{totales[animal]:>9}")

    print("\nClave de columnas:")
    for col, carac, peso in zip(columnas, caracteristicas, pesos):
        print(f"  {col:<4} {carac:<20} peso = {peso}")


def guardar(caracteristicas, pesos, matriz, totales):
    modelo = {
        "caracteristicas": caracteristicas,
        "pesos": pesos,
        "respuestas": matriz,
        "totales": totales,
    }
    with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
        json.dump(modelo, f, indent=4, ensure_ascii=False)


def main():
    animales, caracteristicas = cargar_datos()
    if animales is None:
        return

    print("=" * 45)
    print("   ADIVINA QUIÉN  |  Entrenamiento")
    print("=" * 45)
    print(f"Animales: {', '.join(animales)}")

    print("\nPeso de cada característica:")
    for carac, peso in zip(caracteristicas, calcular_pesos(len(caracteristicas))):
        print(f"  {carac:<20}{peso:>8}")

    matriz = capturar_matriz(animales, caracteristicas)
    pesos, totales = resolver_empates(animales, caracteristicas, matriz)

    imprimir_tabla(animales, caracteristicas, pesos, matriz, totales)
    guardar(caracteristicas, pesos, matriz, totales)
    print(f"\nModelo guardado en '{ARCHIVO_SALIDA}'.")


if __name__ == "__main__":
    main()
