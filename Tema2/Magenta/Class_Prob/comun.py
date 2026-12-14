import json


def leer_json(nombre):
    with open(nombre, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_json(nombre, datos):
    with open(nombre, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


def pedir_etiqueta():
    while True:
        valor = input("¿Es Spam (1) o No Spam (0)?: ").strip()
        if valor in ("0", "1"):
            return int(valor)
        print("Solo se acepta 0 o 1.")
