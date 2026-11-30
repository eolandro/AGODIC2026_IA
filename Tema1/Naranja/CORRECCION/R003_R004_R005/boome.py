import argparse
import anlexsin
import boomeVM
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument(
	"codigo",
	type = argparse.FileType('r')
)
args = parser.parse_args()

def main():
	LineasCodigo = args.codigo.readlines()
	LineasCodigo = [
		linea.strip() for linea in LineasCodigo if linea.strip()
	]
	LineasValidas = [
		anlexsin.linea(linea)[0]
		for linea in LineasCodigo
	]
	print(LineasValidas)
	if not all(LineasValidas):
		print('Error encontrado en: ')
		for linea in LineasCodigo:
			Res = anlexsin.linea(linea)
			if not Res[0]:
				print(Res[1])
		return
	Bloques = anlexsin.bloques(LineasCodigo)
	if not Bloques[0]:
		print('Error encontrado en: ')
		print(Bloques[1])
		return
	BooMe = boomeVM.BoomeVirtualMachine()
	BooMe.loadText(LineasCodigo)
	print(BooMe)
	while BooMe.Estado == "ready":
		BooMe.step()
		print(BooMe)
	print("Terminado")

if __name__ == "__main__":
	main()