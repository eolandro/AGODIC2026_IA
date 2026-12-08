CIERTO = (True,)


RESERVADAS = {"si": "Si", "finsi": "FinSi", "ciclo": "ciclo", "finciclo": "finciclo"}
CIERRE_DE = {"Si": "FinSi", "ciclo": "finciclo"}


def falso(motivo):
    return (False, motivo)


def todos(*objetivos):
    for o in objetivos:
        if not o[0]:
            return o
    return CIERTO

def uhex(c):
    match c:
        case str() if len(c) == 1 and c in "0123456789ABCDEF":
            return CIERTO
    return falso(f"'{c}' no es un digito hexadecimal")


def numhex(valor):
    match list(valor):
        case ["#", a, b, c, d] if todos(uhex(a), uhex(b), uhex(c), uhex(d))[0]:
            return CIERTO
    return falso(f"'{valor}' no es un numero hexadecimal (#HHHH)")


def regs(valor):
    match valor:
        case "R0" | "R1" | "R2" | "R3":
            return CIERTO
    return falso(f"'{valor}' no es un registro (R0..R3)")


def opmat(valor):
    match valor:
        case "+" | "-":
            return CIERTO
    return falso(f"'{valor}' no es un operador (+ o -)")


def movs(valor):
    match valor:
        case "arriba" | "abajo" | "izq" | "der":
            return CIERTO
    return falso(f"'{valor}' no es un movimiento (arriba, abajo, izq, der)")


def operando(valor):
    if regs(valor)[0] or numhex(valor)[0]:
        return CIERTO
    return falso(f"'{valor}' no es registro ni numero hexadecimal")


def opera(a, o, b):
    return todos(operando(a), opmat(o), operando(b))


def asign(tokens):
    match tokens:
        case [r, "=", "sensor", m]:
            return todos(regs(r), movs(m))
        case [r, "=", nh]:
            return todos(regs(r), numhex(nh))
        case [r, "=", a, o, b]:
            return todos(regs(r), opera(a, o, b))
    return falso("asignacion mal formada")

def condicional(num, re, cuerpo):
    return bloque(num, "Si", re, cuerpo)


def ciclos(num, re, cuerpo):
    return bloque(num, "ciclo", re, cuerpo)


def bloque(num, tipo, re, cuerpo):
    r = regs(re)
    if not r[0]:
        return falso([(num, f"'{tipo}': {r[1]}")])
    if not cuerpo:
        return falso([(num, f"el bloque '{tipo}' esta vacio")])
    return lineas(cuerpo)


def linea(elemento):
    num, t = elemento
    match t:
        case ["Si", re, list() as cuerpo, "FinSi"]:
            return condicional(num, re, cuerpo)
        case ["ciclo", re, list() as cuerpo, "finciclo"]:
            return ciclos(num, re, cuerpo)
        case [m]:
            r = movs(m)
        case [_, "=", *_]:
            r = asign(t)
        case _:
            r = falso("instruccion desconocida")
    return r if r[0] else falso([(num, f"{r[1]}  ->  '{' '.join(t)}'")])

def lineas(lista):
    errores = []
    for elemento in lista:
        r = linea(elemento)
        if not r[0]:
            errores += r[1]
    return falso(errores) if errores else CIERTO


def tokenizar(texto):
    resultado = []
    for num, renglon in enumerate(texto.splitlines(), 1):
        tokens = renglon.split()
        if not tokens:
            continue
        tokens[0] = RESERVADAS.get(tokens[0].lower(), tokens[0])
        resultado.append((num, tokens))
    return resultado


def armar(entrada, i=0, abre=None):
    arbol = []
    while i < len(entrada):
        num, t = entrada[i]
        match t:
            case ["FinSi" | "finciclo" as fin]:
                if abre and CIERRE_DE[abre[1]] == fin:
                    return (True, arbol, i + 1)
                return falso([(num, f"'{fin}' no cierra ningun bloque abierto")])
            case ["Si" | "ciclo" as tipo, re]:
                r = armar(entrada, i + 1, (num, tipo))
                if not r[0]:
                    return r
                _, cuerpo, i = r
                arbol.append((num, [tipo, re, cuerpo, CIERRE_DE[tipo]]))
            case ["Si" | "ciclo" as tipo, *_]:
                return falso([(num, f"'{tipo}' debe ir seguido de un solo registro")])
            case _:
                arbol.append((num, t))
                i += 1
    if abre:
        return falso([(abre[0], f"falta '{CIERRE_DE[abre[1]]}' para cerrar '{abre[1]}'")])
    return (True, arbol, i)


def analizar(texto):
    entrada = tokenizar(texto)
    if not entrada:
        return falso([(0, "el programa esta vacio")])
    r = armar(entrada)
    if not r[0]:
        sueltas = [(n, t) for n, t in entrada if t[0] not in CIERRE_DE.values()
                   and t[0] not in CIERRE_DE]
        v = lineas(sueltas)
        extra = [] if v[0] else v[1]
        return falso(sorted(r[1] + extra))
    arbol = r[1]
    v = lineas(arbol)
    return (True, entrada) if v[0] else v
