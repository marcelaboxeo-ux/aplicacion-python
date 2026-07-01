from faker import Faker
import random

# instancia del objeto
falso = Faker()

# aqui se define cuantos datos falsos quiero
limite = 100
#variable para controlar el ciclo
contador = 0

# ciclo para crear los datos
while contador <= limite:
    # crear un usuario
    usuario = falso.user_name()
    # generar un correo con dominio pesonalizado
    email = f"{usuario}@correo.com"
    # celular
    # al numero 33 une un valor aleatorio numerico compuesto por 8 digitos
    celular = "33" +    ''.join([str(random.randint(0,9))for x in range(8)])
    print(celular)
    print(email)
    contador += 1

