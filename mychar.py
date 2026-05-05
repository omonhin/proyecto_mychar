# Función cadena_mas_larga la cual devuelve la string más larga de una lista de str, y si hay dos largas la primera alfabéticamente
def cadena_mas_larga(cadenas: list[str]) -> str:
	# Las siguientes comprobaciones sirven para asegurar que es una lista de strings correcta
	if cadenas is None or not isinstance(cadenas, list):
		raise TypeError("Se esperaba una lista de strings (list[str])")
	for p in cadenas:
		if not isinstance(p, str):
			raise TypeError(f"{p} no es una cadena, es un {type(p).__name__}")
	if not cadenas:     # Si no hay cadenas, devolvemos una cadena vacía
		return ""

	maxlen = max(len(p) for p in cadenas)	# Encontramos cual es la longitud de la cadena más larga
	mayores = [p for p in cadenas if len(p) == maxlen]	# Guardamos todas las cadenas que tienen la mayor longitud (por si son varias)
	return min(mayores, key=lambda p: (p.lower(), p))	# Desempate alfabético sin distinguir mayúsculas/minúsculas

if __name__ == "__main__":
	print("Escribe 5 palabras:")
	palabras: list[str] = []
	while len(palabras) < 5:
		p = input(f"Palabra {len(palabras)+1}: ").strip()
		if not p:
			print("La palabra no puede estar vacía.")
			continue
		if " " in p:
			print("Introduce una sola palabra (sin espacios).")
			continue
		palabras.append(p)

	print(f"La palabra más larga es: {cadena_mas_larga(palabras)}")
