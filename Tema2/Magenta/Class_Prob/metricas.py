from comun import leer_json, guardar_json, pedir_etiqueta


def dividir(a, b):
    return a / b if b else 0.0


def ejecutar_metricas():
    print("\n========== MÉTRICAS ==========")
    predicciones = leer_json("msg1_sistema.json")

    print("Supervisor, clasifica los mensajes nuevos.")
    realidad = []
    conteo = {"TP": 0, "TN": 0, "FP": 0, "FN": 0}

    for pred in predicciones:
        print(f"\nMensaje {pred['id']}: {pred['msg1']}")
        real = pedir_etiqueta()
        realidad.append({**pred, "es_noes": real})

        acierto = "T" if pred["es_noes"] == real else "F"
        clase = "P" if pred["es_noes"] == 1 else "N"
        conteo[acierto + clase] += 1

    tp, tn, fp, fn = conteo.values()
    total = len(predicciones)
    precision = dividir(tp, tp + fp)
    recall = dividir(tp, tp + fn)

    valores = {
        "exactitud": dividir(tp + tn, total),
        "precision": precision,
        "recall": recall,
        "f1": dividir(2 * precision * recall, precision + recall),
        "prevalencia": dividir(tp + fn, total)
    }

    print("\nMatriz de confusión")
    print(f"{'':<18}{'Real Spam':<14}Real No Spam")
    print(f"{'Predicho Spam':<18}{f'{tp} (TP)':<14}{fp} (FP)")
    print(f"{'Predicho No Spam':<18}{f'{fn} (FN)':<14}{tn} (TN)")
    print()
    for nombre, valor in valores.items():
        print(f"{nombre.capitalize():<12}: {valor:.2f}")

    guardar_json("msg1_realidad.json", realidad)
    guardar_json("metricas.json",
                 {**conteo, **{n: round(v, 2) for n, v in valores.items()}})
    print("\nSe generaron msg1_realidad.json y metricas.json")


if __name__ == "__main__":
    ejecutar_metricas()
