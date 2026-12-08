import json
import os
import random

# --- CARGA DEL GRAFO DESDE JSON ---
def cargar_grafo(nombre_archivo="subecolina.json"):
	ruta = os.path.join(os.path.dirname(__file__), nombre_archivo)
	with open(ruta, "r", encoding="utf-8") as f:
		return json.load(f)

def construir_vecinos(aristas):
	"""Convierte la lista [origen, destino, peso] en un diccionario de vecinos."""
	tabla = {}
	for origen, destino, peso in aristas:
		tabla[origen] = tabla.get(origen, []) + [(destino, peso)]
		tabla[destino] = tabla.get(destino, []) + [(origen, peso)]
	return tabla

grafo = cargar_grafo()
tabla_vecinos = construir_vecinos(grafo)

# --- OBTENCIÓN DE VECINOS ---
def obtener_vecinos(nodo):
	"""Devuelve [(vecino, peso), ...] consultando la tabla ya construida."""
	return list(tabla_vecinos.get(nodo, []))

# --- FUNCIÓN EN LUGAR DE LAMBDA ---
def obtener_peso(elemento):
	"""Retorna el peso del camino para ordenar la lista."""
	return elemento[1]

# --- ELECCIÓN DEL SIGUIENTE NODO ---
def elegir_siguiente(actual, candidatos, menor_peso):
	"""Toma el mejor candidato; si hay empate de peso, elige uno al azar."""
	if menor_peso:
		mejor_peso = min(candidatos, key=obtener_peso)[1]
	else:
		mejor_peso = max(candidatos, key=obtener_peso)[1]

	empates = [c for c in candidatos if c[1] == mejor_peso]
	if len(empates) == 1:
		return empates[0]

	elegido = random.choice(empates)
	print(f"  [DECISIÓN RANDOM]: Empate en '{actual}' con peso {mejor_peso} "
		  f"entre {[e[0] for e in empates]}. Se eligió al azar '{elegido[0]}'.")
	return elegido

# --- ALGORITMO HILL CLIMBING ---
def _escalada(raiz, objetivo, limite, menor_peso=True):
	if not grafo:
		print("El grafo no está disponible.")
		return False

	actual = raiz
	camino = [actual]
	cache = []  

	print("\n--- Inicio del Recorrido ---")
	print(f"Paso 0 | Nodo actual: '{actual}' | Caché anteriores: {cache}")

	for paso in range(1, limite + 1):
		if actual == objetivo:
			break

		vecinos = obtener_vecinos(actual)
		candidatos = [v for v in vecinos if v[0] not in cache]

		if not candidatos:
			print(f"\nCamino bloqueado en '{actual}': Todos los vecinos {vecinos} "
				  f"están en el Caché anterior {cache}.")
			return _fracaso(objetivo, limite, camino)

		siguiente, peso = elegir_siguiente(actual, candidatos, menor_peso)

		cache = (cache + [actual])[-3:] 
		actual = siguiente
		camino = camino + [actual]
		print(f"Paso {paso} | Salto a: '{actual}' (Peso: {peso}) | Caché anteriores: {cache}")

	if actual == objetivo:
		print(f"\n¡Éxito! Nodo '{objetivo}' encontrado en {len(camino) - 1} pasos.")
		print(f"Ruta completa: {' -> '.join(camino)}")
		print(f"Caché final de anteriores: {cache}\n")
		return True

	return _fracaso(objetivo, limite, camino)

def _fracaso(objetivo, limite, camino):
	print(f"\nNo se alcanzó el objetivo '{objetivo}' dentro del límite de {limite} pasos.")
	print(f"Ruta explorada: {' -> '.join(camino)}\n")
	return False

def EC(raiz, objetivo, limite=50):
	"""Estrategia Corta (EC): en cada paso elige el vecino de menor peso."""
	print("\n Estrategia Corta (EC)")
	return _escalada(raiz, objetivo, limite, menor_peso=True)

def EL(raiz, objetivo, limite=50):
	"""Estrategia Larga (EL): en cada paso elige el vecino de mayor peso."""
	print("\n Estrategia Larga (EL)")
	return _escalada(raiz, objetivo, limite, menor_peso=False)


print("---------------- R003 Subir Colina ------------")
print(" Estrategia corta -> EC('Ñ', 'V', 30)")
print(" Estrategia Larga -> EL('T', 'Q', 30)")

while True:
	comando = input("Ingrese búsqueda: ")
	if comando.lower() == 'q':
		print("Programa finalizado.")
		break
	try:
		eval(comando)
	except Exception as e:
		print(f"Error de sintaxis: {e}\n")
