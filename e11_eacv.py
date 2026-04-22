#Clases
#EACV
from selectors import SelectSelector

nombre = str(input("Ingrese su nombre: "))
genero = str(input("Que genero es: "))

#Condicional
#EACV
if genero == "M":
    if nombre.lower() < "m":
        grupo = "A"
    else:
        grupo = "B"
else:
    if nombre.lower() > "n":
        grupo = "A"
    else:
        grupo = "B"
print("Eres del grupo: "+ grupo)