#Renta
#EACV
paga = int(input("Ingrese su renta actual: "))

#Condicional
#EACV
if paga <= 10000:
    print("Su impositivo es del 5%")
elif paga <= 20000 and paga > 10000:
    print("Su impositivo es del 15%")
elif paga <= 35000 and paga > 20000:
    print("Su impositivo es del 20%")
elif paga <= 60000 and paga >= 35000:
    print("Su impositivo es del 30%")
else:
    print("Su impositivo es del 45%")