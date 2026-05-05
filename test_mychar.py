import unittest
from mychar import cadena_mas_larga

class Test(unittest.TestCase):
	def test_caso_enunciado(self):
		datos = ["a", "ab", "abc", "dddd", "abcd"]
		self.assertEqual(cadena_mas_larga(datos), "abcd")

	def test_lista_vacia(self):
		self.assertEqual(cadena_mas_larga([]), "")

	def test_empate_alfabetico_ignora_mayus(self):
		datos = ["Zzzz", "zzzz", "aaaa"]
		self.assertEqual(cadena_mas_larga(datos), "aaaa")

	def test_elemento_no_str(self):
		with self.assertRaises(TypeError):
			cadena_mas_larga(["hola", 123, "adios"])

	def test_argumento_invalido(self):
		with self.assertRaises(TypeError):
			cadena_mas_larga(None)

	def test_lista_numeros(self):
		datos = [453, 345, 446]
		with self.assertRaises(TypeError):
			cadena_mas_larga(datos)

	def test_cadenas_iguales(self):
		datos = ["abc", "abc"]
		self.assertEqual(cadena_mas_larga(datos), "abc")

	def test_parametrizadas(self):
		casos = [
			(["Cc", "bb", "AA"], "AA"),
			(["XX", "abc", "yy"], "abc"),
			(["perro", "piano", "barco"], "barco"),
		]
		for datos, esperado in casos:
			with self.subTest(datos=datos):
				self.assertEqual(cadena_mas_larga(datos), esperado)

if __name__ == "__main__":
	unittest.main(verbosity=2)
