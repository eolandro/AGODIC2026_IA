import json
from collections import deque

def cargar_arbol(archivo="busqueda.json"):
	try:
		with open(archivo, "r", encoding="utf-8") as f:
			return json.load(f)
	except FileNotFoundError:
		print(f"Error: No se encontró el archivo '{archivo}'.")
		return []
	except json.JSONDecodeError:
		print(f"Error: El archivo '{archivo}' no tiene un formato JSON válido.")
		return []

arbol = cargar_arbol("busqueda.json")

def obtener_hijos(nodo, arbol):
	"""Devuelve la lista de hijos directos de un nodo."""
	return [hijo for padre, hijo in arbol if padre == nodo]

def mostrar(tipo, objetivo, camino, visitados):
	"""Imprime el resultado de una búsqueda (camino None = no encontrado)."""
	if camino is None:
		print(f"{tipo}: Elemento '{objetivo}' no encontrado.\n")
		return False
	print(f"{tipo}: ¡Elemento buscado '{objetivo}' encontrado!")
	print(f"Ruta: {' -> '.join(camino)}")
	print(f"Nodos explorados ({len(visitados)}): {visitados}\n")
	return True

# --- PRIMERO EN ANCHURA (cola con deque) ---
def pa(inicio, objetivo):
	if not arbol:
		print("El árbol está vacío o no se pudo cargar.\n")
		return False

	cola = deque([[inicio]])      
	visitados = []

	while cola:
		camino = cola.popleft()     
		actual = camino[-1]
		visitados.append(actual)

		if actual == objetivo:
			return mostrar("PA", objetivo, camino, visitados)

		for hijo in obtener_hijos(actual, arbol):
			cola.append(camino + [hijo])

	return mostrar("PA", objetivo, None, visitados)

# --- PRIMERO EN PROFUNDIDAD (recursivo) ---
def pp_recursivo(nodo, objetivo, visitados, camino):
	"""Regresa el camino si encuentra el objetivo, o None si no."""
	visitados.append(nodo)
	if nodo == objetivo:                      
		return camino
	for hijo in reversed(obtener_hijos(nodo, arbol)):
		resultado = pp_recursivo(hijo, objetivo, visitados, camino + [hijo])
		if resultado is not None:             
			return resultado
	return None                              

def pp(inicio, objetivo):
	if not arbol:
		print("El árbol está vacío o no se pudo cargar.\n")
		return False

	visitados = []
	camino = pp_recursivo(inicio, objetivo, visitados, [inicio])
	return mostrar("PP", objetivo, camino, visitados)

# --- CICLO REPL (Read-Eval-Print Loop) ---
print("------- R001 y R002 Busqueda ---------")
print("Ejemplos: ")
print("Primero en Anchura -> pa('OK', 'OKEN')")
print("Primero en Profundidad ->  pp('OK', 'OKEN')")

while True:
	comando = input("Ingrese la búsqueda: ")
	if comando.lower() == 'q':
		print("Programa finalizado.")
		break
	try:
		eval(comando)
	except Exception as e:
		print(f"Error al evaluar la instrucción: {e}")
		print("Sintaxis correcta: pp('O', 'OKEN') o pa('O', 'OKEN')")
