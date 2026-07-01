# pip install faker
from faker import Faker

#tropicalizar a nuestro pais
#
fake = Faker("es_MX")

contador = 0

while contador <= 0:
    email = fake.email()
    celular = fake.phone_number()
    print(email)
    print(celular)
    contador += 1
