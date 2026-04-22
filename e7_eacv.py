#Contraseña
#EACV
contraseña = str(input("Ingrese su contraseña: "))
verificacion = str(input("Verifique su contraseña: "))

#Condicional
#EACV
if contraseña.lower() == verificacion.lower():
    print("Contraseña Valida")