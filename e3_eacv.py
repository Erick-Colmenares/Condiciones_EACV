#Descuentos
#EACV
compra = float(input("Ingrese el total a pagar: "))

#Condicional
#EACV
if compra >= 500:
    print("Tiene un descuento del 20%")
elif compra >= 300 and compra <= 500:
    print("Tiene un descuento del 15%")
elif compra >= 100 and compra <= 299:
    print("Tiene un descuento del 10%")
else:
    print("No hay descuento, lastima")