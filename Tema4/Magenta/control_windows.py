import ctypes
from ctypes import wintypes
import subprocess
import time
from PIL import ImageGrab

ADB_PATH = r"C:\Users\gusta\AppData\Local\Android\Sdk\platform-tools\adb.exe"

user32 = ctypes.windll.user32
user32.SetProcessDPIAware()

_adb_shell = subprocess.Popen(
    [ADB_PATH, "shell"],
    stdin=subprocess.PIPE,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    text=True,
)

BOTONES_POCO = {
    "rojo":     (152, 2220),
    "azul":     (332, 2220),
    "verde":    (511, 2220),
    "amarillo": (691, 2220),
    "naranja":  (871, 2220),
    "morado":   (1051, 2220),
}


def posicion_cursor():
    pt = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y


def tocar_boton_telefono(nombre_color):
    tel_x, tel_y = BOTONES_POCO[nombre_color]
    cmd = f"input swipe {tel_x} {tel_y} {tel_x + 2} {tel_y} 120\n"
    _adb_shell.stdin.write(cmd)
    _adb_shell.stdin.flush()
    time.sleep(0.25)


def captura_pantalla(region=None):
    if region:
        x, y, ancho, alto = region
        return ImageGrab.grab(bbox=(x, y, x + ancho, y + alto))
    return ImageGrab.grab()