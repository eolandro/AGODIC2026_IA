# r009_evaluador.py

import csv

ARCHIVO_PRUEBA = "datos/mensajes_prueba.csv"


def division_segura(numerador, denominador):
    if denominador == 0:
        return 0

    return numerador / denominador


def pedir_clasificacion(numero, mensaje):
    print(f"\nMensaje {numero}: {mensaje}")
    respuesta = input("¿Es Spam o No Spam?: ").strip().lower()

    while respuesta not in ["spam", "no spam"]:
        print("Respuesta inválida. Escribe: Spam o No Spam")
        respuesta = input("Clasificación: ").strip().lower()

    return "Spam" if respuesta == "spam" else "No Spam"


def evaluar():
    with open(ARCHIVO_PRUEBA, "r", encoding="utf-8") as archivo:
        mensajes = list(csv.DictReader(archivo))

    tp = 0
    tn = 0
    fp = 0
    fn = 0

    print("=== R009: EVALUADOR (ADIVINA EL USUARIO) ===")

    for registro in mensajes:
        real = registro["clase_real"]
        predicha = pedir_clasificacion(registro["id"], registro["mensaje"])

        if real == "Spam" and predicha == "Spam":
            tp += 1
        elif real == "No Spam" and predicha == "No Spam":
            tn += 1
        elif real == "No Spam" and predicha == "Spam":
            fp += 1
        elif real == "Spam" and predicha == "No Spam":
            fn += 1

    total = tp + tn + fp + fn

    accuracy = division_segura(tp + tn, total)
    precision = division_segura(tp, tp + fp)
    recall = division_segura(tp, tp + fn)
    prevalence = division_segura(tp + fn, total)

    print("\nMatriz de confusión")
    print("+----------------+--------+----------+")
    print("| Real / Pred.   | Spam   | No Spam  |")
    print("+----------------+--------+----------+")
    print(f"| Spam           | {tp:^6} | {fn:^8} |")
    print(f"| No Spam        | {fp:^6} | {tn:^8} |")
    print("+----------------+--------+----------+")

    print("\nResultados")
    print(f"TP: {tp}")
    print(f"TN: {tn}")
    print(f"FP: {fp}")
    print(f"FN: {fn}")
    print(f"Accuracy: {accuracy:.4f} ({accuracy * 100:.2f}%)")
    print(f"Precision: {precision:.4f} ({precision * 100:.2f}%)")
    print(f"Recall: {recall:.4f} ({recall * 100:.2f}%)")
    print(f"Prevalence: {prevalence:.4f} ({prevalence * 100:.2f}%)")


if __name__ == "__main__":
    evaluar()