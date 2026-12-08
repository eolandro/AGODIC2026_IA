import re
import sys

MOVS = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

def a_indices(casilla, n):
	"""'e4' -> (fila, columna) de la matriz, o None si es inválida."""
	m = re.fullmatch(r"([a-z])(\d{1,2})", casilla.strip().lower())
	if not m:
		return None
	c, num = ord(m[1]) - 97, int(m[2])
	return (n - num, c) if c < n and 1 <= num <= n else None

def a_casilla(f, c, n):
	return f"{chr(97 + c)}{n - f}"

def validos(t, f, c):
	"""Casillas no visitadas a las que puede saltar el caballo desde (f, c)."""
	n = len(t)
	return [(f + df, c + dc) for df, dc in MOVS
			if 0 <= f + df < n and 0 <= c + dc < n and t[f + df][c + dc] == 0]

def recorrer(t, f, c, paso):
	"""Backtracking con regla de Warnsdorff: prueba primero la casilla con menos salidas."""
	t[f][c] = paso
	opciones = sorted(validos(t, f, c), key=lambda p: len(validos(t, *p)))
	if paso == len(t) ** 2 or any(recorrer(t, nf, nc, paso + 1) for nf, nc in opciones):
		return True
	t[f][c] = 0
	return False

def imprimir_tablero(t):
	n = len(t)
	w = len(str(n * n))
	letras = "    " + " ".join(f"{chr(97 + c):^{w + 2}}" for c in range(n))
	borde = "   +" + ("-" * (w + 2) + "+") * n
	filas = [f"{n - f:>2} |" + "|".join(f" {v:>{w}} " for v in fila) + f"| {n - f}\n{borde}"
			 for f, fila in enumerate(t)]
	print(letras, borde, *filas, letras, "", sep="\n")

def recorrido(inicio="a1", n=8):
	pos = a_indices(inicio, n) if isinstance(inicio, str) and 1 <= n <= 26 else None
	if pos is None:
		print(f"Casilla o tamaño inválido: '{inicio}', n={n}. "
			  f"Usa n de 1 a 26 y una casilla dentro del tablero, por ejemplo e4.\n")
		return False

	sys.setrecursionlimit(max(1000, 4 * n * n + 100))
	inicio = inicio.strip().lower()
	t = [[0] * n for _ in range(n)]
	print(f"Tablero {n}x{n}. El caballo entra por la casilla {inicio}.\n")

	if not recorrer(t, *pos, 1):
		print(f"No existe un recorrido completo en un tablero {n}x{n} empezando en {inicio}.\n")
		return False

	ruta = sorted(((f, c) for f in range(n) for c in range(n)), key=lambda p: t[p[0]][p[1]])
	print("¡El caballo recorrio el tablero!\n")
	imprimir_tablero(t)
	print("Recorrido por el caballo:\n" + " -> ".join(a_casilla(f, c, n) for f, c in ruta) + "\n")
	return True

COMANDO = re.compile(r"(?:recorrido\(\s*['\"]?)?([a-z]\d{1,2})['\"]?(?:\s*[, ]\s*(?:n\s*=\s*)?(\d+))?\s*\)?",re.IGNORECASE)

if __name__ == "__main__":
	print("------ R006 Recorrido Caballo ------")
	print("Escribe la casilla de entrada como en ajedrez: columna a-h y fila 1-8.")
	print("Ejemplo: a1")

	while (comando := input("Casilla de entrada: ").strip().lower()) != 'q':
		m = COMANDO.fullmatch(comando)
		if m:
			recorrido(m[1], int(m[2]) if m[2] else 8)
		else:
			print("Escribe una casilla como e4, o con tamaño como e4 6.\n")
	print("Programa finalizado.")
