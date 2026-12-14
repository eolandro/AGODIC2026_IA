from entrenador import ejecutar_entrenador
from detokenizador import ejecutar_detokenizador
from clasificador import ejecutar_clasificador
from metricas import ejecutar_metricas


def main():
    print("===== SISTEMA DE CLASIFICACIÓN DE SPAM =====")
    pasos = (ejecutar_entrenador, ejecutar_detokenizador,
             ejecutar_clasificador, ejecutar_metricas)
    try:
        for paso in pasos:
            paso()
    except FileNotFoundError as error:
        print(f"Falta el archivo: {error.filename}")
    else:
        print("\n===== PROCESO TERMINADO =====")


if __name__ == "__main__":
    main()
