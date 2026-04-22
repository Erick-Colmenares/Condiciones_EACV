#Puntuacion
#EACV
puntos = float(input("Ingrese su puntuacion actual: "))
paga = 2400
resultado = puntos * paga

#Condicional
#EACV
if puntos <= 0:
    print("Su nivel es Inaceptable y recibes 2400")
elif puntos >= 0.4:
    print(" Su nivel es Aceptable y recibes: ", resultado)
elif puntos >= 0.6:
    print("Su nivel es Meritorio y recibes: ", resultado)