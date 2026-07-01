# tupla
# un arreglo unidimencional de datos INMUTABLE
# no puede cambiar en tiempo de ejecucion
# uno de sus usos principales es aplicarlas en BD

# declaracion
#precios = (150, 300, 500, 80, 200)
#print(precios)
# no se puede modificar la tupla
# precios(0) = 160

cuenta_origen = "cliente"
monto = 1000
cuenta_llegada = "destinatario"

transferencia = (cuenta_origen, monto, cuenta_llegada)

print(transferencia)

#------sniffer-----

transferencia[2] = "hacker"

print(transferencia)
