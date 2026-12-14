import re
import unicodedata
from collections import Counter

from comun import leer_json, guardar_json

PALABRAS_VACIAS = set("""
el la los las un una unos unas lo am pm a ante bajo cabe con contra de desde
durante en entre hacia hasta mediante para por segun sin so sobre tras versus
via del al y e ni que o u pero mas sino aunque porque pues como si asi cuando
donde mientras tambien tampoco ademas luego entonces este esta estos estas
esto ese esa esos esas eso aquel aquella aquellos aquellas aquello mi tu su
mis tus sus nuestro nuestra nos me te se les le yo ella nosotros vosotros
ellos ellas
""".split())


def quitar_acentos(texto):
    # Así "mañana" y "manana" cuentan como la misma palabra
    separado = unicodedata.normalize("NFD", texto)
    return "".join(c for c in separado if unicodedata.category(c) != "Mn")


def obtener_tokens(texto):
    limpio = re.sub(r"[^\w\s]", "", quitar_acentos(texto.lower()))
    return [p for p in limpio.split() if p not in PALABRAS_VACIAS]


def ejecutar_detokenizador():
    print("\n========== DETOKENIZADOR ==========")

    total_spam = 0
    en_spam = Counter()
    for mensaje in leer_json("msg0_etiquetados.json"):
        # dict.fromkeys quita repetidos y conserva el orden
        tokens = dict.fromkeys(obtener_tokens(mensaje["msg0"]))
        es_spam = mensaje["es_noes"]
        total_spam += es_spam
        for token in tokens:
            en_spam[token] += es_spam

    tabla = {
        token: round(veces / total_spam, 2) if total_spam else 0.0
        for token, veces in en_spam.items()
    }

    guardar_json("tabla_probabilidades.json", tabla)
    print("Se generó tabla_probabilidades.json")


if __name__ == "__main__":
    ejecutar_detokenizador()
