
import ast
from itertools import islice

def motivo(reinas, fila, columna):
	"""Por qué (fila, columna) choca con una reina ya colocada; None si es seguro."""
	return next((("misma columna" if c == columna else "misma diagonal") + f" que la reina de la fila {f + 1}"
				 for f, c in enumerate(reinas) if c == columna or abs(fila - f) == abs(columna - c)), None)

def es_seguro(reinas, fila, columna):
	return motivo(reinas, fila, columna) is None

def resolver(reinas, n, traza=False):
	"""Genera cada solución (lista con la columna de la reina de cada fila)."""
	p = print if traza else (lambda *_: None)
	fila, sangria = len(reinas), "  " * len(reinas)

	if fila == n:
		yield reinas
		return

	for columna in range(n):
		if es_seguro(reinas, fila, columna):
			p(f"{sangria}Fila {fila + 1} columna {columna + 1} -> libre, se coloca la reina")
			yield from resolver(reinas + [columna], n, traza)  
		else:
			p(f"{sangria}Fila {fila + 1} columna {columna + 1} -> choca, {motivo(reinas, fila, columna)}")

	if fila:
		p(f"{sangria}Fila {fila + 1} sin columnas libres, se regresa a la fila {fila}")

def dibujar(solucion):
	n = len(solucion)
	print("\n".join("      " + " ".join("R" if c == col else "." for c in range(n)) for col in solucion))

def reinas(n=4, traza=True, todas=True):
	if not isinstance(n, int) or n < 1:
		print("\nEl tablero debe tener al menos 1 casilla (n entero)")
		return 0
	print(f"\n\nProblema de las {n} reinas (traza: {traza} - todas las soluciones: {todas})")
	print("-" * 70)

	total = 0
	for total, solucion in enumerate(islice(resolver([], n, traza), None if todas else 1), 1):
		print(f"{'  ' * n if traza else ''}Solucion {total} -> columnas por fila: {[c + 1 for c in solucion]}")
		if traza:
			dibujar(solucion)

	print("-" * 70)
	if total:
		print(f"\nSoluciones encontradas: {total}")
		if traza:
			print("R = reina. No comparten fila, columna ni diagonal.")
	else:
		print(f"\nEl tablero de {n} x {n} no tiene solucion")
	return total

def evaluar(comando):
	"""Ejecuta solo llamadas a reinas(...) con valores literales (sin eval)."""
	llamada = ast.parse(comando, mode="eval").body
	if not (isinstance(llamada, ast.Call) and getattr(llamada.func, "id", None) == "reinas"):
		raise ValueError("solo se permite reinas(n, traza, todas)")
	args = [ast.literal_eval(a) for a in llamada.args]
	kwargs = {k.arg: ast.literal_eval(k.value) for k in llamada.keywords}
	return reinas(*args, **kwargs)

def consola():
	print("\n\nModo consola: reinas(n, traza, todas)")
	print("\nEjemplos:  reinas()   reinas(4, True, False)   reinas(6, False)")
	print("\nEscribe S para volver al menu")
	while (comando := input(">").strip()).upper() != "S":
		if comando:
			try:
				print(evaluar(comando))
			except Exception as error:
				print("Error:", error)

def pedir(mensaje, valido, error):
	while not valido(dato := input(mensaje).strip().lower()):
		print("  " + error)
	return dato

def elegir():
	n = int(pedir("\nNumero de reinas: ", lambda d: d.isdecimal() and int(d) > 0,
				  "Escribe un numero entero mayor que 0"))
	si_no = lambda m: pedir(f"\n{m} (s/n): ", lambda d: d in ("s", "n"), "Responde s o n") == "s"
	traza = si_no("Mostrar cada intento y retroceso (con mas de 6 reinas es muy largo)")
	todas = si_no("Buscar todas las soluciones (n = no, se detiene en la primera)")
	reinas(n, traza, todas)

OPCIONES = """
1. Resolver 4 reinas con traza (el caso del enunciado)
2. Elegir el numero de reinas y las opciones
3. Modo consola (escribir la funcion)
0. Salir"""

def main():
	print("------------ R004 Reinas --------------\n")
	acciones = {"1": lambda: reinas(4, True, True), "2": elegir, "3": consola}
	while (opcion := input(OPCIONES + "\n\nOpcion: ").strip()) != "0":
		acciones.get(opcion, lambda: print("\nOpcion no valida"))()

if __name__ == "__main__":
	main()
