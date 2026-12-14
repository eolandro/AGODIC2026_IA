import json

ARCHIVO = "animales.json"


def pedir_cantidad():
    while True:
        texto = input("¿Cuántos animales vas a registrar? ").strip()
        if texto.isdecimal() and int(texto) >= 2:
            return int(texto)
        print("Escribe un número entero de 2 en adelante.")


def pedir_nuevo(mensaje, registrados):
    usados = [dato.lower() for dato in registrados]
    while True:
        texto = input(mensaje).strip().title()
        if not texto:
            print("No puedes dejarlo en blanco.")
        elif texto.lower() in usados:
            print("Ese dato ya está registrado, escribe otro.")
        else:
            return texto


def main():
    cantidad = pedir_cantidad()

    animales = []
    for numero in range(1, cantidad + 1):
        animales.append(pedir_nuevo(f"Nombre del animal {numero}: ", animales))

    print("\nAhora escribe una característica (palabra clave) por cada animal.")
    caracteristicas = []
    for animal in animales:
        mensaje = f"Característica de {animal}: "
        caracteristicas.append(pedir_nuevo(mensaje, caracteristicas))

    with open(ARCHIVO, "w", encoding="utf-8") as salida:
        json.dump({"animales": animales, "caracteristicas": caracteristicas},
                  salida, indent=4, ensure_ascii=False)

    print(f"\nSe guardó el archivo {ARCHIVO}")


if __name__ == "__main__":
    main()
