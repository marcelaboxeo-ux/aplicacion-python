# estructura IF
# es un bloque de codigo que nos permite evaluar un escenario
# con base a una condicion se toma una decision o se realiza alguna tarea

a = 100
b = 50

# IF ingresa al cuerpo de la estructura cuando la condicion es verdadera

if a > b:
    print("el valor de A es mayor que B")

# IF ELSE - se utiliza cuando expresa algo al ser verdadero o falso

calificacion = 59

if calificacion >= 60:
    print("el estudiane SI aprobo la materia")
else:
    print("el estudiante No aprobo la materia")

    # IF ELIF ELSE
    # este tipo de escructura se utiliza cuando hay mas de un escenario a evaluar

    m = 16000
    v = 16000

    # primero evalua el IF, si es Falso ahora intenta evaluar el Elif, 
    # pero si tambien es FAlso, se va directo al Else

    if m > v:
        print("turno Matutino ganador")
    elif v > m: 
         print("turno Vespertino ganador")
    else:
        print("los turnos empataron")

