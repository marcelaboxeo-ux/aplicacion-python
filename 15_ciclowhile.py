# ciclo while
# estructura repetitiva basada en una CONDICION
# Mientras la prueba logica sea VERDADERA, ejecuta la tarea 
# es necesario controlar el ciclo a traves de una variable (x)

'''
x = 0

while x <= 100:
    print(x)
    # x = x + 1
    x += 1
'''
import time

humedad = 0

while humedad < 80:
    # abrir los aspersores
    print(f"humedad en la tierra:{humedad}%")
    print("aspersores abiertos")
    humedad += 10 
    time.sleep(2)

    if humedad == 80:
        print("se alcanzo el porcentaje de humedad")
        print("se han cerrado los aspersores")
        