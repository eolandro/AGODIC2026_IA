"""
adivinador.py
Paso 3 de "Adivina quién": usa tabla_pesos.json para adivinar el animal.
En cada turno elige la característica que divide a los candidatos lo más
parejo posible, así descarta la mayor cantidad con cada respuesta.
"""
import json

ARCHIVO_MODELO = "tabla_pesos.json"


def cargar_modelo():
    try:
        with open(ARCHIVO_MODELO, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"No existe '{ARCHIVO_MODELO}'. Ejecuta primero entrenador.py")
        return None


def mejor_pregunta(candidatos, disponibles, respuestas):
    """Regresa el índice de la característica con la división más pareja."""
    def desbalance(indice):
        con_si = sum(respuestas[a][indice] for a in candidatos)
        return abs(2 * con_si - len(candidatos))

    return min(disponibles, key=desbalance)


def leer_si_no(mensaje):
    while True:
        r = input(f"{mensaje} (S/N): ").strip().upper()
        if r in ("S", "N"):
            return r == "S"
        print("  -> Contesta con S o N.")


def partida(modelo):
    caracteristicas = modelo["caracteristicas"]
    respuestas = modelo["respuestas"]

    candidatos = list(respuestas)
    disponibles = list(range(len(caracteristicas)))
    turno = 0

    print("\nPiensa en uno de estos animales:")
    print("  " + ", ".join(candidatos))

    while len(candidatos) > 1 and disponibles:
        indice = mejor_pregunta(candidatos, disponibles, respuestas)
        disponibles.remove(indice)
        turno += 1

        valor = 1 if leer_si_no(f"\nPregunta {turno}: ¿tiene/es '{caracteristicas[indice]}'?") else 0
        candidatos = [a for a in candidatos if respuestas[a][indice] == valor]
        print(f"  Quedan {len(candidatos)} posible(s).")

    print("\n" + "-" * 40)
    if len(candidatos) == 1:
        print(f"  ¡Ya sé! Tu animal es: {candidatos[0]}  ({turno} preguntas)")
    elif not candidatos:
        print("  Ningún animal coincide con esas respuestas.")
    else:
        print(f"  No pude decidir entre: {', '.join(candidatos)}")
    print("-" * 40)


def main():
    modelo = cargar_modelo()
    if modelo is None:
        return

    print("=" * 45)
    print("   ADIVINA QUIÉN  |  ¡A jugar!")
    print("=" * 45)

    jugar = True
    while jugar:
        partida(modelo)
        jugar = leer_si_no("\n¿Otra partida?")
    print("\nGracias por jugar.")


if __name__ == "__main__":
    main()
