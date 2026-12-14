from comun import leer_json, guardar_json, pedir_etiqueta


def ejecutar_entrenador():
    print("\n========== ENTRENADOR ==========")
    print("Lee cada mensaje e indica si es spam.")

    etiquetados = []
    for mensaje in leer_json("msg0.json"):
        print(f"\nMensaje {mensaje['id']}: {mensaje['msg0']}")
        etiquetados.append({**mensaje, "es_noes": pedir_etiqueta()})

    guardar_json("msg0_etiquetados.json", etiquetados)
    print("\nSe guardó msg0_etiquetados.json")


if __name__ == "__main__":
    ejecutar_entrenador()
