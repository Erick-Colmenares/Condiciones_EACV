#Sistema de Validacion
#EACV
altura = float(input("Ingrese su estatura para poder pasar: "))

#Condicional
#EACV
if altura >= 1.30:
    print("Adelante")
elif altura >= 1.20 and altura <= 1.29:
    print("Puede entrar, pero con un acompañante")
else:
    print("No puede pasar, lastima")