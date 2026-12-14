import json

ARCHIVO = "tabla_pesos.json"


def leer_tabla():
    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    nombres = datos["caracteristicas"]
    return {fila["nombre"]: dict(zip(nombres, fila["respuestas"]))
            for fila in datos["tabla"]}


def si_o_no(pregunta):
    while True:
        respuesta = input(pregunta + " (S/N): ").strip().upper()
        if respuesta in ("S", "N"):
            return respuesta == "S"
        print("Responde solo con S o N.")


def mejor_pregunta(posibles, pendientes, animales):
    # La mejor pregunta es la que parte a los candidatos casi a la mitad
    def desbalance(carac):
        con_si = sum(animales[a][carac] for a in posibles)
        return abs(len(posibles) - 2 * con_si)

    return min(pendientes, key=desbalance)


def partida(animales):
    posibles = list(animales)
    pendientes = list(next(iter(animales.values())))
    print("\nPiensa en uno de estos animales:", ", ".join(posibles))

    while len(posibles) > 1 and pendientes:
        carac = mejor_pregunta(posibles, pendientes, animales)
        pendientes.remove(carac)
        valor = int(si_o_no(f"¿Tu animal cumple con '{carac}'?"))
        posibles = [a for a in posibles if animales[a][carac] == valor]

    if not posibles:
        print("\nNingún animal coincide con esas respuestas.")
    elif len(posibles) > 1:
        print("\nNo pude decidir entre:", ", ".join(posibles))
    elif si_o_no(f"\n¿Tu animal es {posibles[0]}?"):
        print("¡Adiviné!")
    else:
        print("No acerté. Revisa las respuestas o vuelve a entrenar.")


def main():
    try:
        animales = leer_tabla()
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"No se pudo leer {ARCHIVO}. Ejecuta primero Entrenador.py")
        return

    print("===== ADIVINA QUIÉN =====")
    while True:
        partida(animales)
        if not si_o_no("\n¿Jugar otra vez?"):
            print("¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
