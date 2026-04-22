#Temperatura
#EACV
temperatura = int(input("Como esta el clima: "))

#Condicional
#EACV
if temperatura >= 35:
    print("Alerta: Calor extremo")
elif temperatura >= 26 and temperatura <= 35:
    print("Hace calor")
elif temperatura >= 16 and temperatura <= 25:
    print("Clima agradable")
elif temperatura >= 6 and temperatura <= 15:
    print("Hace frio")
else:
    print("Alerta: Frio extremo")