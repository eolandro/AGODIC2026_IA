CUMPLE = (True,)
CIERRE = {"si": ("Si", "FinSi"), "ciclo": ("ciclo", "finciclo")}


def falla(motivo):
    return (False, motivo)

def y(*objetivos):
    return next((o for o in objetivos if not o[0]), CUMPLE)

def regs(r):
    return CUMPLE if r in ("R0", "R1", "R2", "R3") else falla(f"'{r}' no es un registro")

def uhex(d):
    return len(d) == 1 and d in "0123456789ABCDEF"

def numhex(n):
    match list(n):
        case ["#", a, b, c, d] if all(map(uhex, (a, b, c, d))):
            return CUMPLE
    return falla(f"'{n}' no es un número hexadecimal (#XXXX)")

def valor(v):
    if regs(v)[0] or numhex(v)[0]:
        return CUMPLE
    return falla(f"'{v}' no es registro ni número hexadecimal")

def opmat(o):
    return CUMPLE if o in ("+", "-") else falla(f"'{o}' no es un operador (+ o -)")

def movs(m):
    if m in ("arriba", "abajo", "izq", "der"):
        return CUMPLE
    return falla(f"'{m}' no es un movimiento")

def asign(t):
    match t:
        case [r, "=", "sensor", m]:
            return y(regs(r), movs(m))
        case [r, "=", n]:
            return y(regs(r), numhex(n))
        case [r, "=", a, o, b]:
            return y(regs(r), valor(a), opmat(o), valor(b))
    return falla("asignación mal formada")

def instruccion(t):
    match t:
        case [m]:
            return movs(m)
        case [_, "=", *_]:
            return asign(t)
    return falla("instrucción desconocida")

def bloque(num, tipo, re, cuerpo):
    r = regs(re)
    if not r[0]:
        return falla((num, r[1]))
    if not cuerpo:
        return falla((num, f"bloque '{tipo}' vacío"))
    return lineas(cuerpo)

def linea(elemento):
    num, t = elemento
    match t:
        case ["Si" | "ciclo" as tipo, re, list() as cuerpo, _]:
            return bloque(num, tipo, re, cuerpo)
    r = instruccion(t)
    return r if r[0] else falla((num, f"{r[1]} en '{' '.join(t)}'"))

def lineas(lista):
    match lista:
        case [l]:
            return linea(l)
        case [p, *r]:
            return y(linea(p), lineas(r))
    return falla((0, "el programa está vacío"))

def armar(entrada, cierre=None, abre=0):
    match entrada:
        case []:
            if cierre:
                return falla((abre, f"falta '{cierre}'"))
            return (True, [], [])
        case [(num, [palabra]), *resto] if palabra.lower() in ("finsi", "finciclo"):
            if cierre and palabra.lower() == cierre.lower():
                return (True, [], resto)
            return falla((num, f"'{palabra}' sin bloque que cerrar"))
        case [(num, [palabra, re]), *resto] if palabra.lower() in CIERRE:
            nombre, fin = CIERRE[palabra.lower()]
            r = armar(resto, fin, num)
            if not r[0]:
                return r
            _, cuerpo, resto = r
            elemento = (num, [nombre, re, cuerpo, fin])
        case [elemento, *resto]:
            pass
    r = armar(resto, cierre, abre)
    if not r[0]:
        return r
    return (True, [elemento] + r[1], r[2])

def analizar(texto):
    entrada = [(n, l.split()) for n, l in enumerate(texto.splitlines(), 1) if l.split()]
    r = armar(entrada)
    if not r[0]:
        return r
    programa = r[1]
    v = lineas(programa)
    return (True, programa) if v[0] else v
