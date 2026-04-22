#Menu
#EACV

#Elejir una opcion
#EACV
print("***** Menu *****")
print("1. Cafe")
print("2. Te")
print("3. Chocolate Caliente")
op = int(input("Que desea tomar el dia de hoy: "))

#Condicional
#EACV
if op == 1:
    print("Aqui tiene su Cafe, que lo disfrute!!!")
elif op == 2:
    print("Aqui tiene su Te, que lo disfrute!!!")
elif op == 3:
    print("Aqui tiene su Chocolate Caliente, que lo disfrute!!!")
else:
    print("ERROR, Elija una opcion valida")