def uhex(cadena_hex):
	if len(cadena_hex) != 1:
		return (False,"Longitud incorrecta")
	if cadena_hex.isdigit():
		return (True,)
	if cadena_hex in ["A","B","C","D","E","F"]:
		return (True,)
	return (False,"No es valido")
def numhex(valor):
	match valor:
		case str():
			return numhex(list(valor))
		case ["#",A,B,C,D]:
			R = [uhex(A),uhex(B),uhex(C),uhex(D)]
			R = [e for e in R if not e[0]]
			if not R:
				return (True,)
			return (False,R)
		case _:
			return (False,f"Error desconocido en numhex: {valor}")

def regs(valor):
	if valor in ["R0","R1","R2","R3"]:
		return (True,)
	return (False,f"{valor} no es un registro valido")

def opmat(valor):
	if valor in ["+","-"]:
		return (True,)
	return (False,f"{valor} no es un operador valido")

def movs(valor):
	if valor in ["arriba","abajo","izq","der"]:
		return (True,)
	return (False,f"{valor} no es un movimiento valido")

def opera(lista):
	match lista:
		case [A,B,C]:
			Oper = opmat(B)
			if len(Oper) != 1:
				return (False,[f"{lista} usa {Oper} y no es valido",Oper])
			##opera(A,B,C) :- regs(A),opmat(B),regs(C).
			R = [regs(A),regs(C)]
			N = [len(e) for e in R]
			match N:
				case [1,1]:
					return (True,)
			##opera(A,B,C) :- regs(A),opmat(B),numhex(C).
			R = [regs(A),numhex(C)]
			N = [len(e) for e in R]
			match N:
				case [1,1]:
					return (True,)
			##opera(A,B,C) :- numhex(A),opmat(B),regs(C).
			R = [numhex(A),regs(C)]
			N = [len(e) for e in R]
			match N:
				case [1,1]:
					return (True,)
			##opera(A,B,C) :- numhex(A),opmat(B),numhex(C).
			R = [numhex(A),numhex(C)]
			N = [len(e) for e in R]
			match N:
				case [1,1]:
					return (True,)
			return (False,[f"{lista} no es una operacion valida"])
		case _:
			return (False,f"Error desconocido en opera: {lista}")

def asign(valor):
	match valor:
		##asign(Str) :- split_string(Str," ","",[...]), asign(...).
		case str():
			return asign([e for e in valor.split(' ') if e])
		##asign(R,"=",Nh) :- regs(R),numhex(Nh).
		case [R,"=",Nh]:
			RG = regs(R)
			if len(RG) != 1:
				return (False,[f"{valor} tiene un registro no valido",RG])
			Res = numhex(Nh)
			if len(Res) == 1:
				return (True,)
			return (False,[f"{valor} tiene un hexadecimal no valido",Res])
		##asign(R,"=","sensor",M) :- regs(R),movs(M).
		case [R,"=","sensor",M]:
			RG = regs(R)
			if len(RG) != 1:
				return (False,[f"{valor} tiene un registro no valido",RG])
			Res = movs(M)
			if len(Res) == 1:
				return (True,)
			return (False,[f"{valor} tiene un movimiento no valido",Res])
		##asign(R,"=",A,O,B) :- regs(R),opera(A,O,B).
		case [R,"=",A,O,B]:
			RG = regs(R)
			if len(RG) != 1:
				return (False,[f"{valor} tiene un registro no valido",RG])
			Res = opera([A,O,B])
			if len(Res) == 1:
				return (True,)
			return (False,Res)
		case _:
			return (False,f"Error desconocido en asign: {valor}")

def linea(valor):
	palabras = [e for e in valor.split(' ') if e]
	match palabras:
		case ["Si",Re]:
			RG = regs(Re)
			if len(RG) == 1:
				return (True,)
			return (False,[f"{valor} no es una linea valida",RG])
		case ["ciclo",Re]:
			RG = regs(Re)
			if len(RG) == 1:
				return (True,)
			return (False,[f"{valor} no es una linea valida",RG])
		case ["FinSi"]:
			return (True,)
		case ["finciclo"]:
			return (True,)
		case [M]:
			Mv = movs(M)
			if len(Mv) == 1:
				return (True,)
			return (False,[f"{valor} no es una linea valida",Mv])
		case _:
			A = asign(palabras)
			if len(A) == 1:
				return (True,)
			return (False,[f"{valor} no es una linea valida",A])

def lineas(lista):
	match lista:
		case [L]:
			Res = linea(L)
			if len(Res) == 1:
				return (True,)
			return (False,Res)
		case [P,*R]:
			Res = linea(P)
			if len(Res) != 1:
				return (False,Res)
			return lineas(R)
		case _:
			return (False,f"{lista} no es una lista de lineas valida")

def condicional(lista):
	match lista:
		case ["Si",Re,cuerpo,"FinSi"]:
			RG = regs(Re)
			if len(RG) != 1:
				return (False,[f"{Re} no es un registro valido",RG])
			L = lineas(cuerpo)
			if len(L) != 1:
				return (False,[f"{cuerpo} no es un cuerpo valido",L])
			return (True,)
		case _:
			return (False,f"{lista} no es un condicional valido")

def ciclos(lista):
	match lista:
		case ["ciclo",Re,cuerpo,"finciclo"]:
			RG = regs(Re)
			if len(RG) != 1:
				return (False,[f"{Re} no es un registro valido",RG])
			L = lineas(cuerpo)
			if len(L) != 1:
				return (False,[f"{cuerpo} no es un cuerpo valido",L])
			return (True,)
		case _:
			return (False,f"{lista} no es un ciclo valido")

def bloques(lista):
	pila = []
	for L in lista:
		palabra = L.split(' ')[0]
		if palabra in ["Si","ciclo"]:
			pila.append(palabra)
		if palabra == "FinSi":
			if not pila or pila.pop() != "Si":
				return (False,f"{L} no cierra un Si")
		if palabra == "finciclo":
			if not pila or pila.pop() != "ciclo":
				return (False,f"{L} no cierra un ciclo")
	if pila:
		return (False,f"Falta cerrar: {pila}")
	return (True,)