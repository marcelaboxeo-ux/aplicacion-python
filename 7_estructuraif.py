'''
operadores de comparacion
igual a ==
diferente de !=
mayor que >
mayor o  igual que >=
menor que <
menor o igual que <=
y and
o or
'''
'''
siempre se cominza con if
puedes tener todos los elif que necesites
y de manera opcional puedes agregar un else

orden de prelacion:
de arriba hacia abajo la primera condicion en cumplirse
ahi se ingresa y se detiene la comparacion de otras condiciones
'''

a = 30
b = 20
c = 10

# estructuras anidadas
#identacion: la sangria para el editor y python, con ella conocen la jerarquia del codigo, la forma en que se acomoda el codigo.

if a == b and a == c and b == c:
    print("los 3 valores son iguales")
elif a != b and a != c and b != c:
    print("los 3 valores son dierentes")

    # verificar el numero mas grande
    if a > b and a > c:
        print("el valor en a es el mas grande")
    elif b > a and b > c:
        print("elvalor b es el mas grande")
    else:
        print(" valor en c es el mas grande")

       # verificar el numero mas pequeño
    if a < b and a < c:
        print("el valor en a es el menor")
    elif b < a and b < c:
        print("el valor en b es el menor")
    else:
        print(" el valor en c es el menor")

          # verificar el numero medio
    if a < b and a > c:
        print("El valor en A es el medio")
    elif b < a and b > c:
        print("El valor en B es el medio")
    else:
        print("El valor en C es el medio")
