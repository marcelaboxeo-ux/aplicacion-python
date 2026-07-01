# metodos 
# son funciones que podemos pogramar dentro de nuestras apps
# o bien son funciones que ya vienen pre-programadas en las librerias

# declaracion
# de + nombre ():
def saludo():
    print("hola mundo desde python")

# metodo con argumentos
# los metodos pueden recibir argumentos/ parametros para poder funcionar
# este requiere 2 variables para realizar una suma
def sumar(a,b):
    suma = a + b
    print("el resultado de la suma es:", suma)

# invocar metodos: se mandan llamar a traves de su nombre
saludo()
sumar(10,20)