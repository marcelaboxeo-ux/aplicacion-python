# actualizar listas
productos = ["laptop", "mouse", "teclado", "monitor"]

# listas por compresion
# iterador: es una variable utilizada para recorrer un arreglo
#for producto in productos: ciclo con el interador
#'producto' recorro los elementos de la lista
productos = [producto.title() for producto in productos]

# imprimir cada elemento
for producto in productos:
    #accion a epetir
    print(producto)

    # actualizar ciertos elementos
    productos[1] = "mouse inalambrico"
    productos[3] = "monitor 32 pulgadas"

    print("-"*50)

    # imprimir cada elemento (lista actualizada)
    for producto in productos:
        # accion a repetir
        print(producto)

    # verificar si la lista tiene cierta cantidad de elementos
    if len(productos)>= 3:
        print("la lista contiene 3 o mas elementos")