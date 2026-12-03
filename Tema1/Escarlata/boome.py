import argparse
import sys

import anlexsyn
from BVM import BoomeVirtualMachine

def main():
    parser = argparse.ArgumentParser(description="Intérprete del lenguaje Boome")
    parser.add_argument("codigo", type=argparse.FileType("r", encoding="utf-8"),
                        help="archivo .boome a ejecutar")
    args = parser.parse_args()

    resultado = anlexsyn.analizar(args.codigo.read())
    if not resultado[0]:
        num, motivo = resultado[1]
        print(f"Error en línea {num}: {motivo}")
        sys.exit(1)
    programa = resultado[1]

    boome = BoomeVirtualMachine()
    boome.loadText(programa)
    print(boome)
    while boome.Estado == "ready":
        boome.step()
        print()
        print(boome)

    if boome.Estado == "done":
        print("Boome terminó el programa.")
    else:
        print(f"Boome murió: {boome.Causa}.")


if __name__ == "__main__":
    main()
