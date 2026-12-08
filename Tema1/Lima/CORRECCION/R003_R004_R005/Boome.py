import argparse
import sys
import time

import anlexsyn
from BVM import BoomeVirtualMachine

SEPARADOR = "-" * 46
LEYENDA = "Leyenda: R = Boome   B = bomba   # = obstaculo   . = libre   X = Boome muerto"


def argumentos():
    p = argparse.ArgumentParser(description="Interprete del lenguaje Boome")
    p.add_argument("codigo", type=argparse.FileType("r", encoding="utf-8"),
                   help="archivo .boome a ejecutar")
    p.add_argument("--max-pasos", type=int, default=10000,
                   help="pasos maximos antes de detener (evita ciclos infinitos)")
    p.add_argument("--retardo", type=float, default=0.0,
                   help="segundos de espera entre pasos para ver la animacion")
    p.add_argument("--solo-final", action="store_true",
                   help="muestra solo el estado inicial y el final")
    return p.parse_args()


def main():
    args = argumentos()

    resultado = anlexsyn.analizar(args.codigo.read())
    if not resultado[0]:
        print("Errores en el codigo fuente:")
        for num, motivo in resultado[1]:
            print(f"  Linea {num}: {motivo}")
        sys.exit(1)
    print("Codigo valido.")

    boome = BoomeVirtualMachine(max_pasos=args.max_pasos)
    boome.loadText(resultado[1])
    print(LEYENDA)
    print(SEPARADOR)
    print(boome)

    def mostrar(vm):
        if args.solo_final:
            return
        print(SEPARADOR)
        print(vm)
        if args.retardo:
            time.sleep(args.retardo)

    estado = boome.run(al_paso=mostrar)

    if args.solo_final:
        print(SEPARADOR)
        print(boome)
    print(SEPARADOR)
    print(f"Fin de la ejecucion ({estado}).")


if __name__ == "__main__":
    main()
