# lista de usuarios 
usuarios = ["u1", "u2", "u3", "u4", "u5"]
# lista de contraseñas
contraseñas = ["a123", "b123", "c123", "d123", "e123"]

# solicitar usuario y contraseña
u = input("ingrese su usuario:")
c = input("ingrese su contraseña:")

# verificar que exista el usuario
if u in usuarios:
    # recuperar la posicion (index) del usuario
    indice = usuarios.index(u)
    # verificar la contraseña con base al index del usuario
    if contraseñas[indice] == c:
     print ("acceso correcto")
    else:
       print("acceso denegado")
else:
   print("acceso denegado")