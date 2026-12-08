
MAPA_DEFAULT = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

DIRECCIONES = {"arriba": (-1, 0), "abajo": (1, 0), "izq": (0, -1), "der": (0, 1)}

VERDADERO = 1

ESTADOS = {
    "wait": "Esperando programa",
    "ready": "En ejecucion",
    "done": "Programa terminado",
    "win": "Boome llego a la bomba",
    "dead": "Boome murio",
    "limit": "Detenido por limite de pasos",
}


class BoomeVirtualMachine:

    def __init__(self, mapa=None, inicio=(0, 0), bomba=(5, 9), max_pasos=10000):
        self.Registros = [0, 0, 0, 0]
        self.Mapa = [fila[:] for fila in (mapa or MAPA_DEFAULT)]
        self.RBPos = list(inicio)
        self.BBPos = list(bomba)
        self.Instrucciones = []
        self.RIP = None
        self.Pasos = 0
        self.MaxPasos = max_pasos
        self.Estado = "wait"
        self.Causa = None

    def loadText(self, lineas):
        if self.Estado != "wait" or not lineas:
            return
        self.Instrucciones = list(lineas)
        self.RIP = 0
        self.Estado = "ready"

    def palabra(self, i):
        return self.Instrucciones[i][1][0]

    def buscarCierre(self, abre, cierra):
        nivel = 0
        for i in range(self.RIP, len(self.Instrucciones)):
            if self.palabra(i) == abre:
                nivel += 1
            elif self.palabra(i) == cierra:
                nivel -= 1
                if nivel == 0:
                    return i
        return len(self.Instrucciones)

    def buscarApertura(self, abre, cierra):
        nivel = 0
        for i in range(self.RIP, -1, -1):
            if self.palabra(i) == cierra:
                nivel += 1
            elif self.palabra(i) == abre:
                nivel -= 1
                if nivel == 0:
                    return i
        return 0

    def leer(self, operando):
        if operando.startswith("#"):
            return int(operando[1:], 16)
        return self.Registros[int(operando[1])]

    def escribir(self, registro, valor):
        self.Registros[int(registro[1])] = valor & 0xFFFF

    def verdadero(self, registro):
        return self.leer(registro) == VERDADERO

    def dentro(self, fila, col):
        return 0 <= fila < len(self.Mapa) and 0 <= col < len(self.Mapa[0])

    def sensor(self, direccion):
        df, dc = DIRECCIONES[direccion]
        f, c = self.RBPos[0] + df, self.RBPos[1] + dc
        return self.Mapa[f][c] if self.dentro(f, c) else 1

    def morir(self, causa):
        self.Estado = "dead"
        self.Causa = causa

    def step(self):
        if self.Estado != "ready":
            return
        if self.Pasos >= self.MaxPasos:
            self.Estado = "limit"
            self.Causa = f"se alcanzaron {self.MaxPasos} pasos (posible ciclo infinito)"
            return
        self.Pasos += 1

        num, fetch = self.Instrucciones[self.RIP]
        match fetch:
            case [mov] if mov in DIRECCIONES:
                df, dc = DIRECCIONES[mov]
                self.RBPos = [self.RBPos[0] + df, self.RBPos[1] + dc]
                f, c = self.RBPos
                if not self.dentro(f, c):
                    return self.morir("se salio del mapa")
                if self.Mapa[f][c] == 1:
                    return self.morir("choco con un obstaculo")
                if self.RBPos == self.BBPos:
                    self.Estado = "win"
                    return
            case [r, "=", "sensor", mov]:
                self.escribir(r, self.sensor(mov))
            case [r, "=", nh]:
                self.escribir(r, self.leer(nh))
            case [r, "=", a, "+", b]:
                self.escribir(r, self.leer(a) + self.leer(b))
            case [r, "=", a, "-", b]:
                self.escribir(r, self.leer(a) - self.leer(b))
            case ["Si", re]:
                if not self.verdadero(re):
                    self.RIP = self.buscarCierre("Si", "FinSi")
            case ["FinSi"]:
                pass
            case ["ciclo", re]:
                if not self.verdadero(re):
                    self.RIP = self.buscarCierre("ciclo", "finciclo")
            case ["finciclo"]:
                self.RIP = self.buscarApertura("ciclo", "finciclo")
                return
            case _:
                return self.morir(f"instruccion invalida en linea {num}")

        self.RIP += 1
        if self.RIP >= len(self.Instrucciones):
            self.Estado = "done"

    def run(self, al_paso=None):
        while self.Estado == "ready":
            self.step()
            if al_paso:
                al_paso(self)
        return self.Estado

    def __str__(self):
        regs = "  ".join(
            f"R{i}=#{v:04X}({v})" for i, v in enumerate(self.Registros)
        )
        out = [f"Registros: {regs}"]
        out.append(
            f"Boome: fila {self.RBPos[0]}, col {self.RBPos[1]}   "
            f"Bomba: fila {self.BBPos[0]}, col {self.BBPos[1]}   Pasos: {self.Pasos}"
        )
        if self.Estado == "ready":
            num, tokens = self.Instrucciones[self.RIP]
            out.append(f"Siguiente -> linea {num}: {' '.join(tokens)}")

        ancho = len(self.Mapa[0])
        out.append("    " + " ".join(str(c) for c in range(ancho)))
        out.append("   +" + "--" * ancho + "+")
        for f, fila in enumerate(self.Mapa):
            celdas = []
            for c, valor in enumerate(fila):
                if [f, c] == self.RBPos:
                    celdas.append("X" if self.Estado == "dead" else "R")
                elif [f, c] == self.BBPos:
                    celdas.append("B")
                else:
                    celdas.append("#" if valor == 1 else ".")
            out.append(f"{f:>2} |" + " ".join(celdas) + " |")
        out.append("   +" + "--" * ancho + "+")
        if not self.dentro(*self.RBPos):
            out.append(f"(Boome quedo fuera del mapa en {self.RBPos})")

        estado = f"Estado: {self.Estado} - {ESTADOS[self.Estado]}"
        if self.Causa:
            estado += f": {self.Causa}"
        out.append(estado)
        return "\n".join(out)
