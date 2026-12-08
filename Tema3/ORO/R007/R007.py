"""Come solo: tablero triangular de 15 casillas."""
from functools import cache
from itertools import accumulate

FICHA, LIBRE, LLEGA, COMIDA = "O", ".", "@", "x"
FILAS = 5
POSICIONES = [(f, c) for f in range(FILAS) for c in range(f + 1)]
INDICE = {pos: i for i, pos in enumerate(POSICIONES)}
DIRECCIONES = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1)]

# Cada movimiento es (origen, medio, destino) con indices de 0 a 14
MOVIMIENTOS = [(INDICE[(f, c)], INDICE[(f + df, c + dc)], INDICE[(f + 2 * df, c + 2 * dc)])
               for f, c in POSICIONES for df, dc in DIRECCIONES
               if (f + df, c + dc) in INDICE and (f + 2 * df, c + 2 * dc) in INDICE]

@cache
def buscar(estado):
    """Tupla de movimientos que deja una sola ficha, o None si no se puede."""
    if estado & (estado - 1) == 0:
        return ()
    for origen, medio, destino in MOVIMIENTOS:
        llenas = 1 << origen | 1 << medio
        todas = llenas | 1 << destino
        if estado & todas == llenas:              
            resto = buscar(estado ^ todas)
            if resto is not None:
                return ((origen, medio, destino),) + resto
    return None

def dibujar(celda):
    """Imprime el triangulo; celda(i) da el texto de la casilla i."""
    print("\n".join("    " + " " * 2 * (FILAS - 1 - f)
                    + "  ".join(f"{celda(INDICE[(f, c)]):>2}" for c in range(f + 1))
                    for f in range(FILAS)))
    print()

def pintar(estado, medio=None, destino=None):
    dibujar(lambda i: LLEGA if i == destino else COMIDA if i == medio
            else FICHA if estado >> i & 1 else LIBRE)

def pedir_casilla():
    while not (dato := input("\nQue casilla dejamos vacia? (1-15): ").strip()).isdecimal() \
            or not 1 <= int(dato) <= len(POSICIONES):
        print("eso no vale, pon un numero del 1 al 15")
    return int(dato) - 1

def main():
    print("\n-------- R007 Come Solo ----------")
    print("la idea: ir saltando fichas hasta que quede solo una\n")
    print("asi estan numeradas las casillas:\n")
    dibujar(lambda i: str(i + 1))

    libre = pedir_casilla()
    inicial = ((1 << len(POSICIONES)) - 1) ^ (1 << libre)
    print(f"\n{FICHA} = ficha, {LIBRE} = vacio, {LLEGA} = donde cae, {COMIDA} = la que se come")
    print("\nempezamos asi:\n")
    pintar(inicial)

    print("pensando...")
    solucion = buscar(inicial)
    if solucion is None:
        print(f"\nuf, dejando vacia la {libre + 1} no se puede :(")
        return

    print(f"\nlisto! se puede en {len(solucion)} jugadas\n")
    estados = list(accumulate(solucion, lambda e, m: e ^ (1 << m[0] | 1 << m[1] | 1 << m[2]), initial=inicial))
    for n, ((origen, medio, destino), estado) in enumerate(zip(solucion, estados[1:]), 1):
        print(f"jugada {n}: la {origen + 1} salta a la {destino + 1} y se come la {medio + 1}\n")
        pintar(estado, medio, destino)

    print(f"fin! quedo una sola ficha, en la casilla {estados[-1].bit_length()}")

if __name__ == "__main__":
    main()
