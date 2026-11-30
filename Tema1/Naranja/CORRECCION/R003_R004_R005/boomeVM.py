class BoomeVirtualMachine:
	def __init__(self):
		###################R0,R1,R2,R3
		self.Registros = [ 0, 0, 0, 0]
		self.Instrucciones = []
		self.RIP = None
		###################
		self.Mapa = [
			[0,0,0,0,0,0,0,0,0,0],
			[0,0,0,0,0,0,0,0,0,0],
			[0,0,1,0,0,0,0,1,0,0],
			[0,0,0,0,0,0,0,0,1,0],
			[0,1,0,0,0,1,0,1,0,0],
			[0,0,0,0,0,0,0,0,1,0]
		]
		self.RBPos = [0,0] #posicion robot boome
		self.BBPos = [5,9] #posicion bomba
		self.Estado = "wait"

	def loadText(self,L):
		if not L:
			return
		if not self.Estado == 'wait':
			return
		self.Instrucciones = [
			a for a in L
		]
		self.Estado = "ready"
		self.RIP = 0

	def __str__(self):
		S =  f'R0: {self.Registros[0]} |'
		S += f'R1: {self.Registros[1]} |'
		S += f'R2: {self.Registros[2]} |'
		S += f'R3: {self.Registros[3]} |'
		S += "\n"
		if self.Estado == "ready":
			S += f"Por ejecutar {self.Instrucciones[self.RIP]}"
		S += "\n"
		CM = [fila[::] for fila in self.Mapa]
		if self.Estado in ["ready","wait","done"]:
			x,y = self.RBPos
			CM[x][y] = 'R'
		x,y = self.BBPos
		CM[x][y] = 'B'
		CM = [ [str(e) for e in fila] for fila in CM ]

		for fila in CM:
			S += ' '.join(fila)
			S += "\n"

		S += f"Estado {self.Estado}"
		return S

	
	def valor(self,dato):
		if dato in ["R0","R1","R2","R3"]:
			return self.Registros[int(dato[1])]
		return int(dato[1:],16)

	
	def sensor(self,direccion):
		x,y = self.RBPos
		if direccion == "arriba":
			x -= 1
		if direccion == "abajo":
			x += 1
		if direccion == "izq":
			y -= 1
		if direccion == "der":
			y += 1
		if x < 0 or x >= len(self.Mapa) or y < 0 or y >= len(self.Mapa[0]):
			return 1
		return self.Mapa[x][y]

	def buscarCierre(self,abre,cierra):
		nivel = 0
		i = self.RIP
		while i < len(self.Instrucciones):
			palabra = self.Instrucciones[i].split(' ')[0]
			if palabra == abre:
				nivel += 1
			if palabra == cierra:
				nivel -= 1
				if nivel == 0:
					return i
			i += 1
		return i


	def buscarApertura(self,abre,cierra):
		nivel = 0
		i = self.RIP
		while i >= 0:
			palabra = self.Instrucciones[i].split(' ')[0]
			if palabra == cierra:
				nivel += 1
			if palabra == abre:
				nivel -= 1
				if nivel == 0:
					return i
			i -= 1
		return 0

	def step(self):
		if self.Estado != "ready":
			return
		fetch = self.Instrucciones[self.RIP]
		fetch = fetch.split(" ")
		fetch = [ins for ins in fetch if ins]
		match fetch:
			case ['izq']: # decode
				self.RBPos[1] -= 1 # execute
				if self.RBPos[1] < 0:
					self.Estado = "dead"
					return
			case ['der']:
				self.RBPos[1] += 1
				x,_ = self.RBPos
				if self.RBPos[1] >= len(self.Mapa[x]):
					self.Estado = "dead"
					return
			case ['arriba']:
				self.RBPos[0] -= 1
				if self.RBPos[0] < 0:
					self.Estado = "dead"
					return
			case ['abajo']:
				self.RBPos[0] += 1
				if self.RBPos[0] >= len(self.Mapa):
					self.Estado = "dead"
					return
			case ['Si',Re]:
				if self.valor(Re) != 1:
					self.RIP = self.buscarCierre("Si","FinSi")
			case ['FinSi']:
				pass
			case ['ciclo',Re]:
				if self.valor(Re) != 1:
					self.RIP = self.buscarCierre("ciclo","finciclo")
			case ['finciclo']:
				self.RIP = self.buscarApertura("ciclo","finciclo")
				return
			case [R,'=',Nh]:
				self.Registros[int(R[1])] = self.valor(Nh)
			case [R,'=','sensor',M]:
				self.Registros[int(R[1])] = self.sensor(M)
			case [R,'=',A,'+',B]:
				self.Registros[int(R[1])] = self.valor(A) + self.valor(B)
			case [R,'=',A,'-',B]:
				self.Registros[int(R[1])] = self.valor(A) - self.valor(B)

		x,y = self.RBPos
		if self.Mapa[x][y] == 1:
			self.Estado = "dead"
			return
		if self.RBPos == self.BBPos:
			self.Estado = "boom"
			return

		self.RIP += 1
		if self.RIP >= len(self.Instrucciones):
			self.Estado = "done"