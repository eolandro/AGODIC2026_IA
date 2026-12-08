import argparse
import json
import os
import sys
import time

TAM = 8
LETRAS = "ABCDEFGH"
RAIZ = os.path.dirname(os.path.abspath(__file__))
RUTA_MOVS = os.path.join(RAIZ, "movimientos.json")
RUTA_TOURS = os.path.join(RAIZ, "recorridos.json")
SALTOS = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]
sys.setrecursionlimit(10000)


def nombre(col, fila):
    return f"{LETRAS[col]}{fila + 1}"


def construir_movimientos():
    movs = {}
    for col in range(TAM):
        for fila in range(TAM):
            alcanzables = []
            for dc, df in SALTOS:
                nc, nf = col + dc, fila + df
                if 0 <= nc < TAM and 0 <= nf < TAM:
                    alcanzables.append(nombre(nc, nf))
            movs[nombre(col, fila)] = sorted(alcanzables)
    return movs


def leer_movimientos():
    try:
        with open(RUTA_MOVS, encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if datos == construir_movimientos():
            return datos
    except (OSError, ValueError):
        pass
    datos = construir_movimientos()
    with open(RUTA_MOVS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=2)
    return datos


MOVS = leer_movimientos()


def salidas(casilla, usadas):
    return [v for v in MOVS[casilla] if v not in usadas]


def cercania_centro(casilla):
    col = LETRAS.index(casilla[0])
    fila = int(casilla[1]) - 1
    return (col - (TAM - 1) / 2) ** 2 + (fila - (TAM - 1) / 2) ** 2


def ordenar_hijos(casilla, usadas):
    return sorted(salidas(casilla, usadas),
                  key=lambda v: (len(salidas(v, usadas)), cercania_centro(v), v))


def explorar(casilla, usadas, ruta, bitacora=None):
    ruta.append(casilla)
    usadas.add(casilla)
    hijos = ordenar_hijos(casilla, usadas)
    if bitacora is not None:
        bitacora.append(("entra", casilla, list(ruta), hijos))
    if len(ruta) == TAM * TAM:
        return True
    for hijo in hijos:
        if explorar(hijo, usadas, ruta, bitacora):
            return True
    ruta.pop()
    usadas.remove(casilla)
    if bitacora is not None:
        bitacora.append(("sale", casilla, list(ruta), []))
    return False


def buscar_recorrido(inicio, bitacora=None):
    ruta = []
    if explorar(inicio, set(), ruta, bitacora):
        return ruta
    return None


def recorrido_valido(ruta):
    if len(ruta) != TAM * TAM or len(set(ruta)) != TAM * TAM:
        return False
    return all(b in MOVS[a] for a, b in zip(ruta, ruta[1:]))


def leer_recorridos():
    try:
        with open(RUTA_TOURS, encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if set(datos) == set(MOVS) and all(recorrido_valido(r) for r in datos.values()):
            return datos
    except (OSError, ValueError):
        pass
    datos = {c: buscar_recorrido(c) for c in MOVS}
    with open(RUTA_TOURS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo)
    return datos


def dibujar(ruta):
    pasos = {c: i + 1 for i, c in enumerate(ruta)}
    actual = ruta[-1] if ruta else None
    lineas = ["     " + "    ".join(LETRAS)]
    lineas.append("   +" + "----+" * TAM)
    for fila in range(TAM, 0, -1):
        celdas = []
        for letra in LETRAS:
            casilla = f"{letra}{fila}"
            if casilla not in pasos:
                celdas.append("  . ")
            elif casilla == actual:
                celdas.append(f"*{pasos[casilla]:2d}*")
            else:
                celdas.append(f" {pasos[casilla]:2d} ")
        lineas.append(f" {fila} |" + "|".join(celdas) + "|")
        lineas.append("   +" + "----+" * TAM)
    return "\n".join(lineas)


def mostrar_evento(numero, total, evento):
    tipo, casilla, ruta, hijos = evento
    print("-" * 56)
    if tipo == "entra":
        print(f"[{numero}/{total}] Paso {len(ruta)}: el caballo llega a {casilla}")
        print("Casillas siguientes: " + (", ".join(hijos) if hijos else "ninguna"))
        if not hijos and len(ruta) < TAM * TAM:
            print("Callejón sin salida -> se retrocede")
    else:
        print(f"[{numero}/{total}] Retroceso: se abandona {casilla}")
        print(f"El caballo regresa a {ruta[-1]} y prueba otra casilla")
    print(dibujar(ruta))
    sys.stdout.flush()


def mostrar_final(ruta):
    print("\n" + "=" * 56)
    print(f"RECORRIDO COMPLETO desde {ruta[0]}: {len(ruta)} casillas visitadas\n")
    for i in range(len(ruta) - 1):
        print(f"Salto {i + 1:2d}: {ruta[i]} -> {ruta[i + 1]}")
    print("\nRuta: " + " > ".join(ruta))
    print("\nTablero final:\n")
    print(dibujar(ruta).replace("*", " "))


def pedir_inicio():
    texto = input("Casilla inicial (A1-H8) [A1]: ").strip().upper() or "A1"
    while texto not in MOVS:
        texto = input("Casilla no válida, usa una letra A-H y un número 1-8: ").strip().upper()
    return texto


def main():
    parser = argparse.ArgumentParser(description="Problema de los caballos 2")
    parser.add_argument("--segundos", type=float, default=20.0,
                        help="duración total de la animación del recorrido (por defecto 20)")
    parser.add_argument("--sin-espera", action="store_true",
                        help="muestra el resultado directo, sin animación")
    args = parser.parse_args()

    print("=== PROBLEMA DE LOS CABALLOS 2: RECORRIDO COMPLETO (8x8) ===")

    while True:
        inicio = pedir_inicio()

        if args.sin_espera:
            mostrar_final(leer_recorridos()[inicio])
        else:
            bitacora = []
            ruta = buscar_recorrido(inicio, bitacora)
            if ruta is None:
                print("No existe un recorrido completo desde esa casilla.")
            else:
                pausa = max(args.segundos, 0) / len(bitacora)
                print(f"\n{len(bitacora)} eventos en {args.segundos:.0f} s ({pausa:.2f} s por tablero)\n")
                for i, evento in enumerate(bitacora, 1):
                    mostrar_evento(i, len(bitacora), evento)
                    time.sleep(pausa)
                mostrar_final(ruta)

        if input("\n¿Otro recorrido? (s/n): ").strip().lower() not in ("s", "si", "sí"):
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()
