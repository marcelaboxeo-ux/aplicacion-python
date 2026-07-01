# cadena - texto- alfanumerico - libreria str

nombre = "MaceLa VaLera"
minusculas = nombre.lower()
mayusculas = nombre.upper()
propio = nombre.title()

# concatenar usando la coma ","
# con la coma si puedo concatenar texto con numeros
print("minusculas", minusculas)
print("mayusculas", mayusculas)
print("propio", propio)
print("-"*50)
# concatenar usando el mas "+"
# esta tecnica funciona solo con textos y variables str
print("minusculas"+ minusculas)
print("mayusculas"+ mayusculas)
print("propio"+ propio)
print("-"*50)
# concatenar usando el formato f
# permite invocar/ imprimir el contenido de las variables
print(f"minusculas:{minusculas}")
print(f"mayusculas:{mayusculas}")
print(f"propio:{propio}")
print("-"*50)
