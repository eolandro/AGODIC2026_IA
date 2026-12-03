import json
from pathlib import Path

ARCHIVO_DATOS = Path("datos_animales.json")


def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío.")


def pedir_entero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        print("Escribe un número entero válido.")


def pedir_si_no(mensaje):
    while True:
        respuesta = input(f"{mensaje} [s/n]: ").strip().lower()
        if respuesta in ["s", "si", "sí"]:
            return True
        if respuesta in ["n", "no"]:
            return False
        print("Respuesta inválida. Escribe s o n.")


def capturar_caracteristicas():
    total = pedir_entero("¿Cuántas características vas a registrar? ")
    caracteristicas = []
    claves_usadas = set()

    for i in range(total):
        print(f"\nCaracterística {i + 1} de {total}")
        while True:
            clave = pedir_texto("Clave (sin espacios, ej. cola_larga): ").replace(" ", "_").lower()
            if clave not in claves_usadas:
                claves_usadas.add(clave)
                break
            print("Esa clave ya existe, usa otra.")

        descripcion = pedir_texto("Descripción (ej. Tiene cola larga): ")
        peso = pedir_entero("Peso (entero, mayor = más importante): ")

        caracteristicas.append({
            "clave": clave,
            "descripcion": descripcion,
            "peso": peso,
        })

    return caracteristicas


def capturar_animales(caracteristicas):
    total = pedir_entero("\n¿Cuántos animales vas a registrar? ")
    animales = []
    nombres_usados = set()

    for i in range(total):
        print(f"\nAnimal {i + 1} de {total}")
        while True:
            nombre = pedir_texto("Nombre del animal: ").lower()
            if nombre not in nombres_usados:
                nombres_usados.add(nombre)
                break
            print("Ese animal ya existe, usa otro.")

        atributos = {}
        for caracteristica in caracteristicas:
            atributos[caracteristica["clave"]] = pedir_si_no(
                f"¿{caracteristica['descripcion']}?"
            )

        valor = sum(
            caracteristica["peso"]
            for caracteristica in caracteristicas
            if atributos.get(caracteristica["clave"], False)
        )

        animales.append({
            "nombre": nombre,
            "atributos": atributos,
            "valor_agregado": valor,
        })

    return animales


def main():
    print("=" * 40)
    print(" INICIALIZADOR DEL SISTEMA EXPERTO")
    print("=" * 40)

    caracteristicas = capturar_caracteristicas()
    animales = capturar_animales(caracteristicas)

    datos = {
        "caracteristicas": caracteristicas,
        "animales": animales,
    }

    ARCHIVO_DATOS.write_text(
        json.dumps(datos, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"\nArchivo creado: {ARCHIVO_DATOS}")
    print("\nValores calculados:")
    for animal in animales:
        print(f"{animal['nombre']:15} {animal['valor_agregado']}")


if __name__ == "__main__":
    main()