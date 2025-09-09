from perro import perro
from gato import gato

nombre_perro = input("Ingresa el nombre del perro: ")
edad_perro = int(input("Ingresa la edad del perro: "))
mi_perro = perro(nombre_perro, edad_perro)

nombre_gato = input("ingresa el nombre del gato: ")
edad_gato = int(input("Ingresa la edad del gato: "))
mi_gato = gato(nombre_gato, edad_gato)

mi_perro.ladrar()
mi_gato.maullar() 