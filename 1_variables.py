# variable: un espacio ecervado en la memoria de un dispositivo
#para almacenar informacion de un tipo en especifico

# declarar variables SIN especificar el tipo de dato (tipado dinamico)
# esto en python esta permitido y es soportado
# el interprete decide el tipo de dato a almacenar en la variable
# permite flexibilidad y reutilizacion de variables
nombre = "luis"
edad = 32
altura = 1.86
peso = 90
estatus = True

print(nombre)
print(edad)
print(altura)
print(peso)
print(estatus)

# declarar variables ESPECIFICANDO el tipo de dato
nombre = str("luis")
edad = int(32)
altura = float(1.86)
peso = int(90)
estatus = bool(True)

print("="*50)

print(nombre)
print(edad)
print(altura)
print(peso)
print(estatus)
