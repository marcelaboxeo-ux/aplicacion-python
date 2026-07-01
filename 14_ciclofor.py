# ciclo for
# estructura que permite repetir procesos de manera finita

# declarar un ciclo for a 10 repeticiones
for r in range(0,10):
    print("repeticion:",r)

# ciclo para recorrer un arreglo
lenguajes = ["Python", "Mysql", "java", "C#", "PHP"]

for l in lenguajes:
    print(l)

# utilizar un ciclo para buscar un valor
ids = [10,20,30,40,50,60,70,80,90,100]

id = 50

for x in ids:
    print(x)
    # en cada busqueda comparamos el item con el id buscado
    if id == x:
        print("encontre el id", id)
        break # comando para romper un ciclo

