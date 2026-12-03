DIRECCIONES = {"arriba": (-1, 0), "abajo": (1, 0), "izq": (0, -1), "der": (0, 1)}

class BoomeVirtualMachine:
    def __init__(self):
        self.Registros = [0, 0, 0, 0]  
        self.Mapa = [  
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
            [0, 0, 1, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0, 0, 0, 1, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        ]
        self.RBPos = [0, 0]
        self.BBPos = [3, 5]
        self.Estado = "wait"
        self.Causa = None   
        self.Instrucciones = []
        self.RIP = None     
        self.Actual = None  
        self.pila = []       

    def leer(self, valor):
        if valor.startswith("#"):
            return int(valor[1:], 16)
        return self.Registros[int(valor[1])]

    def escribir(self, registro, valor):
        self.Registros[int(registro[1])] = valor & 0xFFFF

    def verdadero(self, registro):
        return self.leer(registro) == 1

    def dentro(self, fila, col):
        return 0 <= fila < len(self.Mapa) and 0 <= col < len(self.Mapa[0])

    def loadText(self, programa):
        if self.Estado != "wait" or not programa:
            return
        self.Instrucciones = programa
        self.RIP = 0
        self.pila = [[programa, 0, None]]
        self.Actual = self.siguiente()
        self.Estado = "ready" if self.Actual else "done"

    def siguiente(self):
        while self.pila:
            marco = self.pila[-1]
            bloque, i, reg_ciclo = marco
            if i == len(bloque):
                if reg_ciclo and self.verdadero(reg_ciclo):
                    marco[1] = 0
                else:
                    self.pila.pop()
                continue
            marco[1] += 1
            num, ins = bloque[i]
            match ins:
                case ["Si" | "ciclo" as tipo, reg, list() as cuerpo, _]:
                    if self.verdadero(reg):
                        self.pila.append([cuerpo, 0, reg if tipo == "ciclo" else None])
                    continue
            return num, ins
        return None
    
    def step(self):
        if self.Estado != "ready":
            return
        match self.Actual[1]:
            case [mov] if mov in DIRECCIONES:
                df, dc = DIRECCIONES[mov]
                self.RBPos = [self.RBPos[0] + df, self.RBPos[1] + dc]
                f, c = self.RBPos
                
                if not self.dentro(f, c):
                    self.Causa = "se salió del mapa"
                elif self.Mapa[f][c] == 1:
                    self.Causa = "chocó con un obstáculo"
                elif self.RBPos == self.BBPos:
                    self.Causa = "pisó la bomba"
                if self.Causa:
                    self.Estado = "dead"
                    return
            case [r, "=", "sensor", mov]:
                df, dc = DIRECCIONES[mov]
                f, c = self.RBPos[0] + df, self.RBPos[1] + dc
                # Fuera del mapa cuenta como obstrucción.
                self.escribir(r, self.Mapa[f][c] if self.dentro(f, c) else 1)
            case [r, "=", n]:
                self.escribir(r, self.leer(n))
            case [r, "=", a, "+", b]:
                self.escribir(r, self.leer(a) + self.leer(b))
            case [r, "=", a, "-", b]:
                self.escribir(r, self.leer(a) - self.leer(b))
        self.RIP += 1
        self.Actual = self.siguiente()
        if self.Actual is None:
            self.Estado = "done"

    def __str__(self):
        regs = " | ".join(f"R{i}: {v}" for i, v in enumerate(self.Registros))
        tablero = [[str(c) for c in fila] for fila in self.Mapa]
        tablero[self.BBPos[0]][self.BBPos[1]] = "B"
        if self.dentro(*self.RBPos):
            tablero[self.RBPos[0]][self.RBPos[1]] = "X" if self.Estado == "dead" else "R"
        lineas = [regs, f"Boome en (fila {self.RBPos[0]}, columna {self.RBPos[1]})"]
        if self.Estado == "ready":
            num, ins = self.Actual
            lineas.append(f"Paso {self.RIP + 1}, línea {num}: {' '.join(ins)}")
        lineas += [" ".join(fila) for fila in tablero]
        lineas.append(f"Estado: {self.Estado}")
        if self.Causa:
            lineas.append(f"Causa: Boome {self.Causa} en (fila {self.RBPos[0]}, columna {self.RBPos[1]})")
        return "\n".join(lineas)
