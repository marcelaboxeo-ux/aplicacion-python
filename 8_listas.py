'''
lista: arreglo de datos de una dimension
arreglo = coleccion de informacion
item: son los elementos de la list,  con las cosas o valores que estan 
index: la posicion de un elemento dentro de la lista
su caracteristica principal: 
son mutables-se pueden modificar en tiempo de ejecucion
'''

# lista: declaracion y se usa los corchetes     
frutas=[" manzana","pera", "platano","fresa"]

# imprimir
print(frutas)

# conocer el tamaño de la lista
print (" cantidad de elementos:", len(frutas))

#añadir nuevos elementos
frutas.append("naranja")
frutas.append("toronja")
frutas.append("mandarina")

#imprimir la lista actualizada
print("lista actualizada:", frutas)

#añadir elementos en cierta posicion
frutas.insert(4, "zarzamora")
frutas.insert(5,"cereza")

#imprimir la lista actualizada
print("lista actualizada insert:", frutas)

# declarar una nueva lista
frutas_tropicales = ["coco", "mango", "piña", "kiwi"]

# fusionar listas
frutas.extend(frutas_tropicales)

print("lista fusionada:", frutas)

# eliminar con base a nombre
frutas.remove("mandarina")

# eliminar con base al index
frutas.pop(4)

print("lista final:",frutas)

# limpiar la lista
frutas_tropicales.clear()
print(frutas_tropicales)

# eliminar la lista
del frutas_tropicales
print(frutas_tropicales)
