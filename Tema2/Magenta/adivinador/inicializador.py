"""
inicializador.py
Paso 1 de "Adivina quién": registra los animales y una característica
distintiva por cada uno, y los guarda en animales.json
"""
import json

ARCHIVO_SALIDA = "animales.json"


def pedir_entero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit() and int(valor) > 0:
            return int(valor)
        print("  -> Escribe un número entero mayor que 0.")


def pedir_texto_unico(mensaje, ya_registrados):
    while True:
        texto = input(mensaje).strip()
        if not texto:
            print("  -> El campo no puede quedar vacío.")
        elif texto.lower() in [t.lower() for t in ya_registrados]:
            print("  -> Ese valor ya está registrado, prueba con otro.")
        else:
            return texto


def registrar_animales():
    cantidad = pedir_entero("¿Cuántos animales vas a registrar? ")
    animales = []
    for n in range(1, cantidad + 1):
        animales.append(pedir_texto_unico(f"  Animal #{n}: ", animales))
    return animales


def registrar_caracteristicas(animales):
    print("\nAhora escribe una característica que distinga a cada animal.")
    print("Usa solo la palabra clave (ej. 'Plumas', 'Salta', 'Bigotes').\n")
    caracteristicas = []
    for animal in animales:
        caracteristicas.append(
            pedir_texto_unico(f"  Característica de {animal}: ", caracteristicas)
        )
    return caracteristicas


def guardar(animales, caracteristicas):
    datos = {"animales": animales, "caracteristicas": caracteristicas}
    with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


def main():
    print("=" * 45)
    print("   ADIVINA QUIÉN  |  Registro de datos")
    print("=" * 45)

    animales = registrar_animales()
    print(f"\nAnimales registrados ({len(animales)}): {', '.join(animales)}")

    caracteristicas = registrar_caracteristicas(animales)
    print(f"\nCaracterísticas registradas ({len(caracteristicas)}): {', '.join(caracteristicas)}")

    guardar(animales, caracteristicas)
    print(f"\nArchivo '{ARCHIVO_SALIDA}' creado correctamente.")


if __name__ == "__main__":
    main()
