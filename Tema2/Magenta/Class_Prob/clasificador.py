from comun import leer_json, guardar_json
from detokenizador import obtener_tokens

# Si la media supera este valor, el mensaje se marca como spam.
# Se ajustó usando los mensajes de prueba de msg_new.json
UMBRAL = 0.03


def calcular_media(tokens, tabla):
    if not tokens:
        return 0.0
    return sum(tabla.get(t, 0.0) for t in tokens) / len(tokens)


def ejecutar_clasificador():
    print("\n========== CLASIFICADOR (MEDIA) ==========")
    tabla = leer_json("tabla_probabilidades.json")

    resultados = []
    for mensaje in leer_json("msg_new.json"):
        texto = mensaje.get("msg1") or mensaje.get("new_mensaje", "")
        media = calcular_media(obtener_tokens(texto), tabla)
        resultados.append({
            "id": mensaje["id"],
            "msg1": texto,
            "es_noes": int(media > UMBRAL)
        })

    guardar_json("msg1_sistema.json", resultados)
    print("Se generó msg1_sistema.json")


if __name__ == "__main__":
    ejecutar_clasificador()
