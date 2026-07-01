'''
•Declarar una lista llamada 'estudiantes' con 5 nombres
•Usando append agregar 3 estudiantes más
•Usando insert agregar 1 estudiante en la posición 0 y uno en la posición 1
•Declarar una lista nueva llamada 'nuevo_grupo' con 3 nombres y fusionarla con la de estudiantes
•Eliminar a un estudiante por su nombre y a otro que se encuentre en la posición 4
•Verificar la cantidad de elementos de la lista 'estudiantes'
•Implementar una estructura IF que Si la cantidad de estudiantes es mayor a 5 diga
    "Grupo con el cupo minimo de estudiantes",
    caso contrario diga "Gestionar más estudiantes"
•Borrar la lista 'nuevo_grupo' e imprimirla para corroborar que está vacía
'''

# declarar lista
estudiantes = ["luis", "mario", "sara", "mely", "jose"]
# imprimir
print(estudiantes)

# conocer el tamaño de la lista
print (" cantidad de personas:", len(estudiantes))

#añadir 3 nuevos elementos
estudiantes.append("karla")
estudiantes.append("pablo")
estudiantes.append("marisol")

#imprimir la lista actualizada
print("lista actualizada:", estudiantes)

#añadir elementos en posicion 0 y 3
estudiantes.insert(0, "alberto")
estudiantes.insert(3,"keny")

#imprimir la lista actualizada
print("lista actualizada insert:", estudiantes)

# declarar un nuevo grupo
nuevo_grupo = ["gabriel", "ninfa", "saul", "maru"]

# fusionar listas
estudiantes.extend(nuevo_grupo)

print("lista fusionada:", estudiantes)

# eliminar con base a nombre
estudiantes.remove("maru")

# eliminar con base al index
estudiantes.pop(4)

print("lista final:",estudiantes)

# verificar si la lista tiene cierta cantidad de personas
if len(estudiantes)>= 3:
        print("la lista contiene 3 o mas personas")

# Definimos la cantidad de estudiantes 
cantidad_estudiantes = 6

# Estructura IF
if cantidad_estudiantes > 5:
    print("Grupo con el cupo minimo de estudiantes")
else:
    print("Gestionar más estudiantes")

 # eliminar la lista
del nuevo_grupo
print(nuevo_grupo)                           